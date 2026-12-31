#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C
uuid=moon-pup@fcitx.local
src=themes/gnome/$uuid
dest=${XDG_DATA_HOME:-$HOME/.local/share}/gnome-shell/extensions/$uuid
[[ -d $src ]] || { echo '请在解压后的完整安装包中运行'; exit 1; }
[[ $(gnome-shell --version) =~ ^GNOME\ Shell\ 50([.]|$) ]] || { echo '动态版仅适配 GNOME Shell 50'; exit 1; }
command -v fcitx5 >/dev/null || { echo '请先安装 Fcitx 5'; exit 1; }
active() { gnome-extensions info "$1" | grep -E 'State: +ACTIVE$' >/dev/null; }
active kimpanel@kde.org || { echo '请先启用 https://extensions.gnome.org/extension/261/kimpanel/'; exit 1; }
if active kitsune@fcitx.local 2>/dev/null; then
    echo "请先停用茶狐动态版，避免两个主题同时接管候选框"; exit 1
fi
if [[ -e $dest || -L $dest ]]; then
    [[ ! -L $dest ]] && diff -qr "$src" "$dest" || { echo "已有不同版本，请先备份并移走 $dest"; exit 1; }
else
    mkdir -p "$(dirname "$dest")"
    mkdir "$dest"
    cp -R "$src/." "$dest/"
fi
if gnome-extensions enable "$uuid" && active "$uuid"; then
    echo '星野小狗已启用，输入 xingguang 查看候选框'
else
    echo "文件已复制，请注销重新登录，再执行 gnome-extensions enable $uuid"
fi
