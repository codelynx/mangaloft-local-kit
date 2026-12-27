#!/bin/bash
# For the kit's maintainers: make the ZIP that people download, from the last commit. Uploads nothing.
#   scripts/make_zip.sh OUTPUT-FOLDER
set -e
out="$(cd "${1:?Name a folder for the ZIP}" && pwd)/mangaloft-local-kit.zip"
cd "$(dirname "$0")/.."
[ -z "$(git status --porcelain)" ] || { echo "Commit your changes first."; exit 1; }
[ ! -e "$out" ] || { echo "$out already exists."; exit 1; }
git archive --format=zip --prefix=mangaloft-local-kit/ -o "$out" HEAD
echo "$out  $(git rev-parse --short HEAD)"
shasum -a 256 "$out"
