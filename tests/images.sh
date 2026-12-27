#!/usr/bin/env bash
# No registry writes. Optionally supply a directory of legacy pairs for migration.
set -euo pipefail
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp Dockerfile Dockerfile.* "$work/"
cp -R scripts entrypoint.sh welcome.txt status.sh USAGE.md EXAMPLES.md .github/binaries.py "$work/"
mode=build
if [[ $# == 1 ]]; then
  cp "$1"/{crictl,dive_linux,skopeo}_{amd64,arm64} "$work/"
  mode=legacy
fi
cd "$work"
for tool in crictl dive skopeo; do
  python3 binaries.py "$tool" "$mode"
  python3 binaries.py "$tool" check
  python3 binaries.py "$tool" install
  rm "$tool.tar"
done
for arch in amd64 arm64; do
  for variant in full lite; do
    recipe=Dockerfile
    smoke='crictl --version; dive --version; skopeo --version'
    if [[ $variant == lite ]]; then
      recipe=Dockerfile.lite
      smoke='crictl --version'
    fi
    start=$SECONDS
    docker build --platform "linux/$arch" --iidfile image.id -f "$recipe" .
    image=$(cat image.id)
    echo "$variant $arch build took $((SECONDS-start))s"
    test "$(docker image inspect --format '{{.Architecture}}' "$image")" = "$arch"
    docker run --rm --network none --platform "linux/$arch" --entrypoint /bin/sh "$image" -ec "$smoke"
  done
done
