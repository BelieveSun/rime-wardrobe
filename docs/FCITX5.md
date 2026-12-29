# 茶狐 Kitsune · Linux 安装说明

适用 Fcitx 5 经典用户界面。此包提供静态候选框，包含小狐狸、背景、高亮和翻页箭头。无需安装 Android APK，无需 root 权限。它不安装输入引擎或 GNOME 扩展。

## 安装

先确认正在使用 Fcitx 5，已安装配置工具和经典用户界面。将 fcitx5.zip 完整解压。以下两种方式任选一种。

**使用安装脚本**。在解压后的目录右键打开终端，确认同一目录内有 install.sh 和 kitsune-tea 文件夹，运行

```bash
bash install.sh
```

脚本只复制当前用户的主题文件。相同版本重复安装会跳过，有差异的旧目录会移至 themes 下的隐藏备份目录，具体位置在终端输出。

**手动复制**。文件管理器按 Ctrl+H 显示隐藏文件，将整个 kitsune-tea 文件夹复制到 ~/.local/share/fcitx5/themes/。缺少目录时可自行创建。若已设置 XDG_DATA_HOME，请使用该路径下的 fcitx5/themes/。同名目录请先备份。

默认路径应为 ~/.local/share/fcitx5/themes/kitsune-tea/theme.conf，旁边有 fox.png、panel.png、focus.png、prev.png、next.png。请勿多套一层文件夹。

## 启用和检查

1. 打开 Fcitx 5 配置工具，或运行 fcitx5-configtool。
2. 打开「附加组件」，找到「经典用户界面」，点右侧配置按钮。若看不到该项，尝试显示高级选项并确认已安装经典界面组件。
3. 将「主题」设为「茶狐 Kitsune」或 kitsune-tea，点击应用。开启跟随系统深色模式时，深色主题也请选择茶狐。
4. 在文本编辑器切换到中文，输入 huli，查看候选框右上角的小狐狸。未出现时关闭并重新打开配置工具，再从托盘菜单重启 Fcitx 5。

GNOME 的 Kimpanel、桌面面板扩展或应用内候选窗可能接管显示。此时原生经典主题不会控制该窗口。可临时切回经典界面进行比较，安装器不会替你改动桌面设置。

## 回退

先选回之前的主题，再移走上述 kitsune-tea 文件夹。如需恢复同名旧版，将备份中的 kitsune-tea 复制回 themes 目录。主题安装不改 Rime 方案和用户词库。

动态版仅适用于 GNOME Shell 50 + Fcitx 5 + Kimpanel，详见[兼容性及独立安装包说明](https://github.com/BelieveSun/rime-wardrobe/blob/main/docs/KITSUNE.md)。
