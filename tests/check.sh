#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
python3 tests/check.py "$@"
bash tests/moon-pup.sh
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
javac --release 8 -encoding UTF-8 -d "$tmp" android/src/org/rimewardrobe/installer/BundleCheck.java tests/CheckBundle.java
java -cp "$tmp" org.rimewardrobe.installer.CheckBundle ${WANXIANG_ZIP:+"$WANXIANG_ZIP"}
unzip -q dist/fcitx5.zip -d "$tmp/unpacked"
export XDG_DATA_HOME="$tmp/data"
base="$XDG_DATA_HOME/fcitx5/themes"
bash "$tmp/unpacked/install.sh"
bash "$tmp/unpacked/install.sh"
test -f "$base/kitsune-tea/theme.conf"
echo '本地定制' >> "$base/kitsune-tea/theme.conf"
bash "$tmp/unpacked/install.sh"
grep -q '本地定制' "$base"/.kitsune-backup.*/kitsune-tea/theme.conf
diff -qr "$tmp/unpacked/kitsune-tea" "$base/kitsune-tea"
