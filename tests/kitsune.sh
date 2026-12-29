#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
for file in themes/gnome/*/*.js; do node --input-type=module --check < "$file"; done
python3 tools/kitsune/package.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unzip -q dist/fcitx5-kitsune-animated.zip -d "$tmp"
cd "$tmp"
export HOME=$tmp XDG_DATA_HOME=$tmp/data PATH="$tmp:$PATH"
printf '#!/bin/sh\necho "GNOME Shell ${VERSION:-50.1}"\n' >gnome-shell
printf '#!/bin/sh\nexit 0\n' >fcitx5
cat >gnome-extensions <<'MOCK'
#!/bin/sh
case "$1" in
 info) echo "State: ${STATE:-ACTIVE}";;
 list) echo kitsune@fcitx.local;;
 disable) test "$2" = kitsune@fcitx.local || exit 1; touch disabled;;
esac
MOCK
chmod +x gnome-extensions gnome-shell fcitx5
dest=$XDG_DATA_HOME/gnome-shell/extensions/kitsune@fcitx.local
if VERSION=49 bash install.sh || STATE=INACTIVE bash install.sh; then exit 1; fi
test ! -e "$dest"
bash install.sh
bash install.sh
test -s "$dest/extension.js"
touch "$dest/extra"
if bash install.sh || bash uninstall.sh; then exit 1; fi
test ! -e disabled
rm "$dest/extra"
bash uninstall.sh
test -f disabled
test ! -e "$dest"
test -s kitsune-backup.*/kitsune@fcitx.local/extension.js
bash uninstall.sh
