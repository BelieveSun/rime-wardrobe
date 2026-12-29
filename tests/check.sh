#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
python3 tests/check.py "$@"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
javac --release 8 -encoding UTF-8 -d "$tmp" android/src/org/rimewardrobe/installer/BundleCheck.java tests/CheckBundle.java
java -cp "$tmp" org.rimewardrobe.installer.CheckBundle ${WANXIANG_ZIP:+"$WANXIANG_ZIP"}
