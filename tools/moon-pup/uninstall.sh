#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
uuid=moon-pup@fcitx.local
dest=${XDG_DATA_HOME:-$HOME/.local/share}/gnome-shell/extensions/$uuid
[[ -e $dest || -L $dest ]] || { echo '未安装'; exit 0; }
[[ ! -L $dest ]] && diff -qr "themes/gnome/$uuid" "$dest" || { echo '内容不同，保留原目录'; exit 1; }
if gnome-extensions list | grep -Fx "$uuid" >/dev/null; then
    gnome-extensions disable "$uuid"
fi
backup=$(mktemp -d "$HOME/moon-pup-backup.XXXXXXXX")
mv "$dest" "$backup/"
echo "已移至 $backup，请注销重新登录"
