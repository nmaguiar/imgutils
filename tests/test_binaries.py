"""Offline regression tests. Run with python3 -B -m unittest discover -s tests."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github/binaries.py"
WORKFLOWS = ROOT / ".github/workflows"
TOOLS = ("crictl", "skopeo", "dive")


class Fixture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, PATH=f"{self.root}:{os.environ['PATH']}")

    def stub(self, name, body):
        path = self.root / name
        path.write_text("#!/bin/sh\nset -eu\n" + body)
        path.chmod(0o755)


class Release(Fixture):
    def test_lookup(self):
        # Run the actual Dockerfile shell against real lightweight and annotated
        # tags, with a different default branch tip and a controlled HTTP result.
        source = self.root / "source"
        source.mkdir()

        def git(*args):
            return subprocess.check_output(["git", "-c", "user.name=test", "-c",
                                            "user.email=test@example.org", *args], cwd=source)
        git("init", "-q")
        git("commit", "-qm", "release", "--allow-empty")
        expected = git("rev-parse", "HEAD")
        git("tag", "v1")
        git("tag", "-am", "release", "v2")
        git("commit", "-qm", "default", "--allow-empty")
        git("branch", "branch-only")
        self.stub("curl", '''
test "$1" = --output
printf '%s' "$BODY" > "$2"
printf '%s' "$STATUS"
exit "$EXIT_CODE"
''')
        command = (ROOT / "Dockerfile.crictl").read_text().split("RUN set -eu;")[1].split(" && make")[0]
        command = "set -eu;" + command.replace("https://github.com/kubernetes-sigs/cri-tools.git",
                                                '"$SOURCE"').replace("/tmp/release.json", "release.json")
        for flag in ("--fail", "--retry 5", "--connect-timeout 15", "--max-time 60", "--retry-max-time"):
            self.assertIn(flag, command)
        good = '{"tag_name":"v1"}'
        cases = [(good, 200, 0), ('{"tag_name":"v2"}', 200, 0), (good, 500, 22),
                 (good, 403, 0), (good, 302, 0), (good, 200, 28)]
        cases += [(body, 200, 0) for body in ("", "{}", "{", good+"{", good+good,
                  '{"tag_name":null}', '{"tag_name":"null"}', '{"tag_name":42}',
                  '{"tag_name":""}', '{"tag_name":"bad..tag"}', '{"tag_name":"branch-only"}',
                  '{"tag_name":"v1^{}"}', '{"tag_name":"absent"}')]
        for i, (body, status, code) in enumerate(cases):
            with self.subTest(case=i):
                dest = self.root / str(i)
                dest.mkdir()
                result = subprocess.run(["sh", "-c", command], cwd=dest, capture_output=True,
                                        env=dict(self.env, SOURCE=str(source), BODY=body,
                                                 STATUS=str(status), EXIT_CODE=str(code)))
                self.assertEqual(result.returncode == 0, i < 2, result.stderr)
                if i < 2:
                    self.assertEqual((dest / ".git/HEAD").read_bytes(), expected)


class Pairs(Fixture):
    def setUp(self):
        super().setUp()
        self.stub("docker", '''
case "$1" in
 build) echo built >> calls; test "$FAULT" != failure; echo image ;;
 create) echo container ;;
 cp)
   case "$3" in
     *amd64) machine=76 ;;
     *arm64)
       machine=267
       case "$FAULT" in
         partial) exit 0 ;;
         interrupt) kill -TERM "$PPID"; exit 1 ;;
         wrong) machine=76 ;;
       esac ;;
   esac
   printf '\\177ELF\\002\\001\\001' > "$3"
   dd if=/dev/zero bs=1 count=11 2>/dev/null >> "$3"
   printf "\\\\$machine" >> "$3"
   dd if=/dev/zero bs=1 count=100 2>/dev/null >> "$3"
   if [ "$FAULT" != mode ]; then chmod 755 "$3"; fi ;;
 rm) : ;;
 run) test "$FAULT" != corrupt; echo "$TOOL version 1.0" ;;
 *) exit 2 ;;
esac
''')

    def workspace(self, name, tool):
        work = self.root / name
        work.mkdir()
        shutil.copy(ROOT / f"Dockerfile.{tool}", work)
        return work

    def invoke(self, work, tool, mode, fault="", ok=True):
        result = subprocess.run(["python3", SCRIPT, tool, mode], cwd=work, capture_output=True,
                                env=dict(self.env, FAULT=fault, TOOL=tool))
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_cold_warm_migration_and_recipe(self):
        for tool in TOOLS:
            with self.subTest(tool=tool):
                work = self.workspace(tool, tool)
                self.invoke(work, tool, "build")
                self.invoke(work, tool, "check", "failure")
                self.invoke(work, tool, "install")
                self.assertEqual((work / "calls").read_text(), "built\n")
                archive = work / f"{tool}.tar"
                archive.unlink()
                self.invoke(work, tool, "legacy")
                self.invoke(work, tool, "check")
                original = archive.read_bytes()
                archive.write_bytes(original[:800])
                self.invoke(work, tool, "check", ok=False)
                changed = bytearray(original)
                offset = changed.index(b"ELF") + 70
                changed[offset] ^= 1
                archive.write_bytes(changed)
                self.invoke(work, tool, "check", ok=False)
                archive.write_bytes(original)
                before = self.invoke(work, tool, "info")
                (work / f"Dockerfile.{tool}").write_text("FROM scratch")
                self.assertNotEqual(before, self.invoke(work, tool, "info"))
                self.invoke(work, tool, "check", ok=False)
                self.invoke(work, tool, "legacy", ok=False)

    def test_failed_refresh(self):
        for tool in TOOLS:
            work = self.workspace(tool, tool)
            self.invoke(work, tool, "build")
            archive = work / f"{tool}.tar"
            original = archive.read_bytes()
            for fault in ("failure", "interrupt", "partial", "wrong", "mode", "corrupt"):
                with self.subTest(tool=tool, fault=fault):
                    self.invoke(work, tool, "build", fault, ok=False)
                    self.assertEqual(archive.read_bytes(), original)
                    self.invoke(work, tool, "check")

    def test_concurrent_jobs(self):
        def job(name):
            work = self.workspace(name, "crictl")
            self.invoke(work, "crictl", "build")
            self.invoke(work, "crictl", "install")
        with ThreadPoolExecutor(5) as pool:
            list(pool.map(job, ["scheduled", "manual", "lite", "full", "pre-release"]))

    def test_select_previous_generation(self):
        import json
        import textwrap
        shared = (WORKFLOWS / "prepare-binary.yml").read_text()
        block = shared.split("      - id: previous")[1].split("        run: |\n")[1]
        script = textwrap.dedent(block.split("      - uses:")[0])
        self.stub("gh", 'printf "%s" "$RESPONSE"')
        output = self.root / "output"
        prefix = "imgutils-v1-crictl-deadbeef-"
        entries = [
            {"ref": "refs/heads/main", "key": prefix + "7-2"},
            {"ref": "refs/pull/42/merge", "key": prefix + "6-1"},
            {"ref": "refs/heads/main", "key": "imgutils-v1-crictl-other-5-1"},
            {"ref": "refs/heads/main", "key": prefix + "4-2"},
        ]
        for count in (3, 4):
            env = dict(self.env, GITHUB_REPOSITORY="fixture", GITHUB_OUTPUT=str(output),
                       PREFIX=prefix, BAD=prefix+"7-2", TOOL="crictl",
                       RESPONSE=json.dumps({"actions_caches": entries[:count]}))
            result = subprocess.run(["bash", "-eo", "pipefail", "-c", script],
                                    cwd=self.root, env=env, capture_output=True)
            self.assertEqual(result.returncode == 0, count == 4, result.stderr)
            self.assertIn(b"::warning::", result.stdout)
            self.assertEqual(output.read_text(), "key="+prefix+"4-2\n" if count == 4 else "")

    def test_workflow_contract(self):
        shared = (WORKFLOWS / "prepare-binary.yml").read_text()
        self.assertIn("github.run_id }}-${{ github.run_attempt", shared)
        self.assertIn("github.ref == 'refs/heads/main'", shared)
        self.assertIn("github.event_name != 'pull_request'", shared)
        self.assertIn("!inputs.fresh && steps.rebuild.outcome == 'failure'", shared)
        self.assertLess(shared.index("Require a complete validated pair"), shared.index("actions/cache/save"))
        for name, count, fresh in [("build-image", 3, False), ("build-image-lite", 1, False),
                                   ("pre-release", 3, True)] + [(f"build-{t}", 1, True) for t in TOOLS]:
            text = (WORKFLOWS / f"{name}.yml").read_text()
            self.assertNotIn("DELETE", text)
            self.assertEqual(text.count("uses: ./.github/workflows/prepare-binary.yml"), count)
            self.assertEqual(text.count("fresh: true"), count if fresh else 0)
