#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base="${XDG_DATA_HOME:-$HOME/.local/share}/fcitx5/themes"
target="$base/moon-pup"
for f in theme.conf pup.png focus.png panel.png next.png prev.png; do
    [[ -f "moon-pup/$f" ]] || { echo "缺少 $f，请完整解压星野小狗安装包。" >&2; exit 1; }
done
mkdir -p "$base"
if [[ -e "$target" || -L "$target" ]]; then
    if diff -qr moon-pup "$target" >/dev/null 2>&1; then
        echo "星野小狗已安装，文件相同。"
        exit 0
    fi
    backup=$(mktemp -d "$base/.moon-pup-backup.XXXXXX")
    mv -- "$target" "$backup/moon-pup"
    echo "已备份原主题到 $backup/moon-pup"
fi
if ! cp -R -- moon-pup "$target"; then
    echo "复制失败，请检查目标目录和备份。" >&2
    exit 1
fi
echo "已安装到 $target"
echo "请在 Fcitx 5 配置 → 附加组件 → 经典用户界面中选择星野小狗，点击应用。"
