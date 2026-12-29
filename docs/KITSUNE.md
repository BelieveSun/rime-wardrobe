# 茶狐动态版 · Linux

这是 v1.0 发布后补充的独立 GNOME 扩展。动态包内含扩展源码和绘图脚本，原标签和 source.zip 不含此补充包。无需安装静态主题或 Android APK，不修改 Rime 方案。

## 兼容性

- 扩展仅声明支持 GNOME Shell 50。本机原版运行环境为 Wayland、GNOME Shell 50.1、Fcitx 5.1.19 和 [Input Method Panel（Kimpanel）](https://extensions.gnome.org/extension/261/kimpanel/) 92。重新打包版尚未重新登录实测。
- GNOME 其他大版本无法通过安装检查。X11、其他 Kimpanel 版本未验证。扩展依赖 Kimpanel 的候选框结构，升级后若样式失效，可单独停用茶狐。
- 必须由 Kimpanel 显示候选词。应用内自绘候选窗不会改变。关闭 GNOME 系统动画后保留静态外观。
- KDE Plasma、Xfce 等桌面若使用 Fcitx 5 经典用户界面，请选 [静态版](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/fcitx5.zip)。动态包不适用于 Windows、macOS 或 Android。

## 安装与检查

先在当前用户的 GNOME 会话中启动 Fcitx 5，安装并启用上方链接中的 Kimpanel，确认输入时已有候选窗。解压动态包，在包含 INSTALL.md 的目录打开终端，无需 sudo。

```bash
bash install.sh
```

默认安装到 ~/.local/share/gnome-shell/extensions/kitsune@fcitx.local。若已有不同版本，脚本会停止。先停用旧版，将旧目录移出 extensions 并备份，注销重新登录后再安装。

若提示尚未启用，保存工作并注销重新登录，再执行以下命令。两个扩展都应显示 ACTIVE。

```bash
gnome-extensions enable kitsune@fcitx.local
gnome-extensions info kimpanel@kde.org
gnome-extensions info kitsune@fcitx.local
```

在编辑器输入 huli，保持候选框打开几秒，观察眨眼、动耳和摇尾。若只有样式没有动作，检查系统动画设置。包内 docs/tea.gif 为同一绘制代码生成的模拟预览。

## 停用与卸载

执行 `gnome-extensions disable kitsune@fcitx.local` 恢复普通 Kimpanel。要卸载，在原解压目录执行 `bash uninstall.sh`，脚本将匹配的扩展目录移到家目录备份，保留 Kimpanel。需要改用经典主题时，请确认候选窗已交由经典用户界面显示。
