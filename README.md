# 万象衣橱 · Rime Wardrobe

在 Linux 上给 Fcitx 5 换一套候选框，在 Android 上给同文换一把带声调数字行的键盘。

**3 款桌面主题 · 11 款手机主题 · 1 个 Android 安装助手**
独立社区项目，适配 [万象拼音](https://github.com/amzxyz/rime-wanxiang)。当前为 1.9.1 社区测试版，尚未在 Android 真机完成验收。

![茶狐候选框模拟图](docs/tea.png)

## 选择安装方式

| 想做什么 | 构建产物 | 操作 |
| --- | --- | --- |
| 只换电脑候选框 | fcitx5.zip | 把所选主题目录放入 Fcitx 5 主题目录 |
| 只换手机键盘 | trime.zip | 合并主题、字体和背景到同文用户目录 |
| 为万象增加双向切换 | schemas.zip | 配合万象自然码辅助版 v18.4.3 使用 |
| 一次安装万象和手机主题 | rime-wardrobe-debug.apk | 使用社区测试版，首次安装需联网 |

### Linux · Fcitx 5

茶狐、紫藤夜、小狗分别对应 kitsune-tea、floral-lace、floral-lace-light。解压后将需要的目录放入
`~/.local/share/fcitx5/themes/`，保留目录里的 theme.conf 和 PNG 文件。在 Fcitx 5 配置的「附加组件 → 经典用户界面」选择主题。使用独立候选框扩展的桌面可能接管渲染。本项目不替换 GNOME 扩展。

| 紫藤夜背景 | 小狗背景 |
| --- | --- |
| ![紫藤夜](themes/fcitx5/floral-lace/background.png) | ![小狗](themes/fcitx5/floral-lace-light/background.png) |

### Android · 同文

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
