"""Build and validate one immutable, two-architecture workflow artifact."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

# Only these recipes accept the pre-migration, unversioned cache layout.
LEGACY = {
    "crictl": "0f242fa542da53c86d78f10f23ff927618981f480b220165eb247d8ecb66670f",
    "dive": "08be5a05745be20922ef27d0e18a194046af2fa5c6fe6987d4678fbeecadfa2a",
    "skopeo": "b69757b9629aebcc9c5037e6acde5a15c33aba060862a20577efea718a063811",
}
MACHINES = {"amd64": 62, "arm64": 183}


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def build(tool, directory, names):
    # No shared image tags, container names or global pruning.
    image = run("docker", "build", "--no-cache", "--quiet", "--platform=linux/amd64",
                "-f", f"Dockerfile.{tool}", ".")
    container = run("docker", "create", "--platform=linux/amd64", image)
    try:
        for name in names:
            subprocess.run(["docker", "cp", f"{container}:/{name}", directory / name], check=True)
    finally:
        subprocess.run(["docker", "rm", container], check=True)


def validate(path, arch):
    if path.is_symlink() or not path.is_file() or path.stat().st_mode & 0o111 != 0o111:
        raise ValueError(f"Missing or non-executable {path}")
    data = path.read_bytes()
    if (len(data) < 64 or data[:7] != b"\x7fELF\x02\x01\x01"
            or int.from_bytes(data[18:20], "little") != MACHINES[arch]):
        raise ValueError(f"Expected Linux {arch} ELF in {path}")
    return hashlib.sha256(data).hexdigest()


def smoke(path, arch, tool):
    # Skopeo can dynamically link against Alpine libraries.
    command = 'exec /candidate --version'
    if tool == "skopeo":
        command = 'apk add --no-cache --quiet skopeo >&2 && ' + command
    version = run("docker", "run", "--rm", "--platform", f"linux/{arch}",
                  "-v", f"{path.resolve()}:/candidate:ro", "alpine:edge", "sh", "-ec", command)
    print(arch, version)
    if tool not in version.lower() or not any(c.isdigit() for c in version):
        raise ValueError(f"Unexpected {tool} version")
    return version


def prepare(tool, mode, directory):
    prefix = "dive_linux" if tool == "dive" else tool
    files = {f"{prefix}_{arch}": arch for arch in MACHINES}
    recipe = hashlib.sha256(Path(f"Dockerfile.{tool}").read_bytes()).hexdigest()
    archive = Path(f"{tool}.tar")
    if mode == "info":
        print(f"prefix=imgutils-v1-{tool}-{recipe}-")
        print(f"legacy={str(LEGACY[tool] == recipe).lower()}")
        print(f"glob={prefix}_*")
        return

    if mode == "build":
        build(tool, directory, files)
    elif mode == "legacy":
        if recipe != LEGACY[tool]:
            raise ValueError("Incompatible legacy recipe")
        directory = Path(".")
    elif mode in ("check", "install"):
        with tarfile.open(archive, "r:") as bundle:
            if bundle.getnames() != [*files, "manifest.json"]:
                raise ValueError("Incomplete or unexpected archive contents")
            for member in bundle:
                if not member.isfile() or member.size > 256 * 1024**2:
                    raise ValueError("Invalid archive entry")
                path = directory / member.name
                path.write_bytes(bundle.extractfile(member).read())
                path.chmod(member.mode & 0o777)
    else:
        raise ValueError(mode)

    manifest = {"recipe": recipe, "sha256": {
        name: validate(directory / name, arch) for name, arch in files.items()}}
    if mode in ("check", "install"):
        if json.loads((directory / "manifest.json").read_text()) != manifest:
            raise ValueError("Recipe or checksum mismatch")
        if mode == "install":
            for name in files:
                (directory / name).replace(name)
        return

    versions = [smoke(directory / name, arch, tool) for name, arch in files.items()]
    if versions[0] != versions[1]:
        raise ValueError("Mismatched versions")
    with tarfile.open(archive, "w") as bundle:
        for name in files:
            bundle.add(directory / name, arcname=name)
        data = json.dumps(manifest).encode()
        info = tarfile.TarInfo("manifest.json")
        info.size = len(data)
        bundle.addfile(info, io.BytesIO(data))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        prepare(sys.argv[1], sys.argv[2], Path(tmp))
