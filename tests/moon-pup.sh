#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export HOME="$tmp" XDG_DATA_HOME="$tmp/data" PATH="$tmp:$PATH"
unzip -q dist/fcitx5-moon-pup.zip -d "$tmp/classic"
unzip -q dist/fcitx5-moon-pup-animated.zip -d "$tmp/live"
cd "$tmp"
bash classic/install.sh
bash classic/install.sh
diff -qr classic/moon-pup data/fcitx5/themes/moon-pup
uuid=moon-pup@fcitx.local
node --input-type=module --check < "live/themes/gnome/$uuid/extension.js"
printf '#!/bin/sh\necho "GNOME Shell ${VERSION:-50.1}"\n' >gnome-shell
printf '#!/bin/sh\nexit 0\n' >fcitx5
cat >gnome-extensions <<'MOCK'
#!/bin/sh
case "$1" in
 info) case "$2" in
    kitsune@*) echo "State: ${FOX:-INACTIVE}";;
    kimpanel@*) echo "State: ${PANEL:-ACTIVE}";;
    *) echo "State: ACTIVE";;
 esac;;
 list) echo moon-pup@fcitx.local;;
 disable|enable) test "$2" = moon-pup@fcitx.local;;
esac
MOCK
chmod +x gnome-extensions gnome-shell fcitx5
dest=data/gnome-shell/extensions/$uuid
if VERSION=49 bash live/install.sh || PANEL=INACTIVE bash live/install.sh || FOX=ACTIVE bash live/install.sh; then exit 1; fi
test ! -e "$dest"
bash live/install.sh
bash live/install.sh
diff -qr "live/themes/gnome/$uuid" "$dest"
touch "$dest/custom"
if bash live/install.sh || bash live/uninstall.sh; then exit 1; fi
rm "$dest/custom"
bash live/uninstall.sh
test ! -e "$dest"
test -s moon-pup-backup.*/"$uuid"/extension.js
