# Binary cache regression checks

Run from the repository root with Python 3, Git, jq, Bash and actionlint.

```sh
python3 -B -m unittest discover -s tests -v
actionlint
```

The offline suite substitutes curl, Docker and the cache listing API. It uses
real Git tags and runs the Dockerfile checkout commands, the pair handler and
the workflow fallback filter. The concurrency test uses separate workspaces.
GitHub cache visibility, reservations and artifact transfer require hosted CI.

## Local integration

Use Docker with Linux AMD64 and ARM64 support, network access and enough free
space on both the host and Docker volume for the Go builders and full images.
On Docker Desktop check host free space separately from the VM.

```sh
# Cold build of all three pairs followed by four image builds
bash tests/images.sh

# Alternatively supply a directory containing all six legacy executables
bash tests/images.sh /path/to/pairs
```

Both modes check versions on each platform, round-trip the pair archives,
build full and Lite locally, and run offline version commands as each image's
configured user. They leave Docker build cache and local images in place.
Neither mode logs in or pushes. The regular image and pre-release workflows
publish images and should not be dispatched for this test.

## Cache compatibility

Each key contains a format version, tool, Dockerfile SHA-256, run ID and
attempt. Bump the format version in `.github/binaries.py` for incompatible
archive or validation changes. Keep the legacy hashes fixed when editing
recipes. Unversioned caches have no provenance manifest, so migration is
limited to the initial recipes and requires matching executable versions
on both platforms. A successful scheduled or manual refresh writes a new
generation. GitHub can still evict older entries under its retention limits.
