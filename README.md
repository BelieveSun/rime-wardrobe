# 万象衣橱 · Rime Wardrobe

在 Linux 上给 Fcitx 5 换一套候选框，在 Android 上给同文换一把带声调数字行的键盘。

**星野小狗、茶狐桌面主题 · 11 款手机主题 · Android 安装助手 1.0**

> 本项目的自有代码、主题插画和文档由 AI 根据维护者的需求生成并调整。万象方案、同文模板和第三方字体的作者与许可见 [来源清单](NOTICE.md)。这是独立社区项目，非万象或同文官方发布。

## 星野小狗 · 新增桌面主题

![星野小狗动态版的三种表情](docs/moon-pup.png)

GNOME Shell 50 + Kimpanel 用户可使用动态版。小狗会随候选框变化眨眼、歪头，停顿久了会打瞌睡。使用 Fcitx 5 经典用户界面的桌面可选择静态版。

[安装、兼容与卸载](docs/MOON-PUP.md) · 两版可从当前源码运行 `bash build.sh themes` 构建，不包含在下方 v1.0 下载中。

## 下载 1.0

| 平台 | 下载 | 适用场景 |
| --- | --- | --- |
| Linux | [茶狐动态版](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/fcitx5-kitsune-animated.zip) | 仅 GNOME Shell 50 + Fcitx 5 + Kimpanel，[兼容性与安装](docs/KITSUNE.md) |
| Linux | [茶狐静态版 fcitx5.zip](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/fcitx5.zip) | Fcitx 5 经典用户界面，内含安装脚本及说明 |
| Android | [万象衣橱 1.0 APK](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/rime-wardrobe-1.0.apk) | 安装万象及 11 款手机主题，首次需联网 |
| Android | [手机皮肤包 trime.zip](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/trime.zip) | 已有方案，只换皮肤 |
| Rime | [方案配置 schemas.zip](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/schemas.zip) | 已安装万象自然码辅助版 v18.4.3，手动合并配置 |

[全部发布文件、源码与校验值](https://github.com/BelieveSun/rime-wardrobe/releases/tag/v1.0)

## 茶狐动态版

![茶狐动态候选框模拟预览](docs/tea.gif)

候选框弹出后，小狐狸会眨眼、动耳和摇尾。上图由扩展绘制代码生成。原版在 Wayland、GNOME Shell 50.1、Fcitx 5.1.19、Kimpanel 92 下运行。X11 和其他 Kimpanel 版本未验证。关闭系统动画后只显示静态外观。

先启用 [Kimpanel](https://extensions.gnome.org/extension/261/kimpanel/)，解压动态包，在解压目录运行 `bash install.sh`。如提示需要重新登录，请按[安装和卸载说明](docs/KITSUNE.md)操作。此包为 v1.0 后补，包内含源码，另有[独立校验文件](https://github.com/BelieveSun/rime-wardrobe/releases/download/v1.0/fcitx5-kitsune-animated.zip.sha256)。

## 茶狐静态版

适用于使用 Fcitx 5 经典用户界面的桌面，包括 KDE Plasma、Xfce。

![茶狐候选框模拟图](docs/tea.png)

请先安装 Fcitx 5 和经典用户界面。下载上面的 **fcitx5.zip**，完整解压，在包含 install.sh 和 kitsune-tea 的目录打开终端，运行

```bash
bash install.sh
```

无需 sudo。脚本会备份内容不同的同名主题。也可以手动把整个 kitsune-tea 文件夹复制到 `~/.local/share/fcitx5/themes/`，确认文件路径为 `~/.local/share/fcitx5/themes/kitsune-tea/theme.conf`。

1. 打开 Fcitx 5 配置工具（fcitx5-configtool），进入「附加组件 → 经典用户界面 → 配置」。
2. 选择「茶狐 Kitsune」并应用。若启用了深色主题自动切换，请同时设置深色主题。
3. 在编辑器输入 huli，检查候选框右上角的小狐狸。如果列表尚未刷新，从托盘重启 Fcitx 5。

本包是静态主题。若 GNOME 的 Kimpanel 或应用内候选窗接管显示，请查看[安装、排查和回退说明](docs/FCITX5.md)。

## Android 安装

**请先备份同文用户目录。** 1.0 使用独立发布签名，尚未完成真机验收。若装过同包名的社区调试版（1.9.1），需先卸载调试安装助手，保留同文输入法。

![十一款手机主题模拟图](docs/gallery.png)

**只换皮肤**时，请先备份同名文件。解压 trime.zip，把需要的 .trime.yaml 和 backgrounds、fonts 两个文件夹合并到同文的 Rime 用户目录根层，保留原目录中的其他资源。重新部署并选主题。特殊的 47 键布局根据 wanxiang_pro 和 wanxiang_pro_pinyin 两个方案 ID 启用，其他方案使用同文默认布局。

**安装助手**适用于 Android 7.0 及以上。先让同文使用可写的外部用户目录，完整备份该目录，再选择相同路径。点「一键安装 / 更新万象」，完成后在同文重新部署。安装器会写入方案、词库、Lua、同名皮肤，合并方案列表，必要时补充方案名。它不会替你完整备份所有文件。恢复时请用安装前的备份还原目录并重新部署。

社区包名为 org.rimewardrobe.installer，和旧版 com.wanxiang.oneclick 可以并存。**两者可能修改相同的输入法目录**。不要在两边反复安装。若只换皮肤，优先使用独立包。

### 试打

| 模式 | 输入「你好」 | 先按反引号，再查「煜」 |
| --- | --- | --- |
| 自然码双拼 | nihk | horili |
| 全拼 | nihao | huorili |

清空正在输入的内容，长按空格切换。双拼键帽下方显示韵母，数字行可输入声调。若不能切换，先在同文中确认两个方案都已勾选并部署成功。

## 本地构建

在 Linux 仓库根目录运行。只打包主题需要 Python 3.10+、Bash 和 PyYAML，内置插画已生成。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
./build.sh themes
python3 tests/check.py
```

Android 构建还需 JDK 17 或 21、zip、Android SDK。先设置 ANDROID_HOME 并将 sdkmanager 加入 PATH。

```bash
sdkmanager "platforms;android-34" "build-tools;34.0.0"
./build.sh debug
tests/check.sh dist/rime-wardrobe-debug.apk
```

产物在 dist/。测试签名在用户状态目录单独生成，不写入仓库。发布签名、手动安装方案、绘图脚本和上游版本见 [构建与发布说明](docs/BUILD.md)。

## 授权和隐私

- [许可与来源清单](NOTICE.md) · [GPL-3.0-or-later](LICENSE) · [万象方案 CC BY 4.0](licenses/CC-BY-4.0.txt) · [字体 OFL 1.1](themes/trime/fonts/Comfortaa-OFL.txt)
- [安装器权限、网络和数据说明](docs/PRIVACY.md)
- [版本差异与验证范围](CHANGELOG.md)

提交新主题时请同时说明图案、字体和配置的来源与许可。请勿提交手机备份、用户词库、含私人输入的截图或签名文件。

友情链接 ·  [LINUX DO](https://linux.do/)
