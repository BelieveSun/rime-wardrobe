# 星野小狗 Moon Pup

![快速输入、停顿、打盹三个状态](moon-pup.png)

上图由 GNOME Shell 50.1 隔离会话使用模拟候选数据截取。两个版本均只改变桌面候选框，沿用输入法字体，不安装方案、词库或字体。任选一版，不需要 sudo。

## 经典版

适用于 Fcitx 5 经典用户界面。解压 fcitx5-moon-pup.zip，在解压目录执行 `bash install.sh`，也可以手动复制 moon-pup 到用户的 fcitx5/themes 目录。打开 Fcitx 5 配置工具，在附加组件的经典用户界面中选择「星野小狗 Moon Pup」。如使用深色模式自动切换，请同时设置深色主题。不同内容的旧版会移动到主题目录下的隐藏备份目录。卸载时先切换主题，再移走 moon-pup。

静态版使用深紫底色、暖黄选中项和固定小狗插画。GNOME 的 Kimpanel 或应用自绘窗口可能接管显示，详见 [经典界面排查](FCITX5.md)。

## GNOME 动态版

面向 GNOME Shell 50 与标准 [Input Method Panel（Kimpanel）](https://extensions.gnome.org/extension/261/kimpanel/)。需要 Fcitx 5。扩展依赖 Kimpanel 的候选框结构，遇到无法识别的结构会跳过。未验证其他 Shell 版本、定制 Kimpanel、X11 会话及所有分数缩放组合。

1. 启用标准 Kimpanel，停用茶狐及其他候选框美化扩展。若曾直接修改 Kimpanel，先备份并恢复原版。
2. 解压 fcitx5-moon-pup-animated.zip，在解压目录运行 `bash install.sh`。保留该目录以便卸载。
3. 若 Shell 尚未发现扩展，注销后重新登录，运行 `gnome-extensions enable moon-pup@fcitx.local`。
4. 连续输入拼音后稍作停顿，观察眨眼、歪头和打盹。关闭系统动画会保留静态画面。扩展只监听界面变化，不保存输入内容。

运行 `gnome-extensions disable moon-pup@fcitx.local` 可停用。卸载用 `bash uninstall.sh`，仅移走与安装包一致的副本。升级前请先用旧包卸载。

候选框位置由 Kimpanel 和桌面管理。皮肤不替换定位代码，也不会按固定倍数修改坐标。若混合缩放时跨屏，先停用本扩展复测，记录显示器布局、缩放和应用使用的 Wayland 或 XWayland 后端。

## 从源码构建

在源码根目录按 docs/BUILD.md 安装 Python 依赖，运行 `bash build.sh themes`，两个包均生成在 dist/。如需重新绘制静态素材，额外安装 PyGObject、GdkPixbuf、librsvg 和 Pillow，执行 `python3 tools/moon-pup/render.py`。
