#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base="${XDG_DATA_HOME:-$HOME/.local/share}/fcitx5/themes"
target="$base/kitsune-tea"
for f in theme.conf fox.png focus.png panel.png next.png prev.png; do
    [[ -f "kitsune-tea/$f" ]] || { echo "缺少 $f，请完整解压茶狐安装包。" >&2; exit 1; }
done
mkdir -p "$base"
if [[ -e "$target" || -L "$target" ]]; then
    if diff -qr kitsune-tea "$target" >/dev/null 2>&1; then
        echo "茶狐已安装，文件相同。"
        exit 0
    fi
    backup=$(mktemp -d "$base/.kitsune-backup.XXXXXX")
    mv -- "$target" "$backup/kitsune-tea"
    echo "已备份原主题到 $backup/kitsune-tea"
fi
if ! cp -R -- kitsune-tea "$target"; then
    echo "复制失败，请检查目标目录和备份。" >&2
    exit 1
fi
echo "已安装到 $target"
echo "请在 Fcitx 5 配置 → 附加组件 → 经典用户界面中选择茶狐，点击应用。"
