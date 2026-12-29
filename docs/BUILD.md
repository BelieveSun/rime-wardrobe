# 构建与发布说明

## 源文件和产物

- themes/fcitx5 只保留茶狐经典界面主题。tools/fox.py 生成对应美术。使用项目根目录作为工作目录。重绘需要 Pillow、PyGObject、Pycairo、librsvg 和 Noto Sans CJK。
- themes/trime/palettes 保存十一份配色。tools/themes.py 从 vendor/trime/trime.yaml 和配色生成主题，用独立的键盘生成逻辑定义键位、提示、按压和方案绑定。上游文件保留原许可头。不要手改 dist/assets。
- tools/landscapes.py 使用 NumPy、Pillow 生成背景。tools/pets.py 使用 PyGObject、librsvg 绘制动物。工具会直接改写同名资源，请在干净工作树内操作。
- Cloud Mist Round 可从 [Comfortaa 字重可变字体](https://github.com/google/fonts/tree/main/ofl/comfortaa) 重新生成。将原文件存为仓库根目录 Comfortaa.ttf，核对 SHA-256 为 0fc3f45dc48b614db9c39181502544b37217ecbf8bee2fb35886992bc96c5bd3，安装 fonttools 后运行 python3 tools/font.py。使用自有字体名并保留原版权与 OFL。
- 运行 ./build.sh themes 后执行 python3 tools/gallery.py，打开 dist/gallery.html 查看模拟布局。仓库预览采用 1528 × 1632 视口。实际候选栏、字体、图案缩放由同文版本及设备决定。

## 万象上游

以 [万象 v18.4.3 自然码辅助版](https://github.com/amzxyz/rime-wanxiang/releases/download/v18.4.3/rime-wanxiang-zrm-fuzhu.zip) 为基线。
SHA-256 为 1944b1181fe97b38840ad3f515b6557045a4bafbe5423ad5232a6052726230fe。首次安装需要访问 GitHub，已有合格缓存会直接复用。资源包不可用或校验失败时停止，不改用未经验证的其他版本。若要更新，先核查版本许可、配置兼容性及附件，再一起更新 BundleCheck.java、界面、说明和方案文件。

手动部署时先将上游包解压至独立测试目录，再覆盖 schemas.zip 中四个 schema.yaml。全新目录可复制两个 custom.yaml，已有用户目录请手动合并 patch，特别要保留其他输入方案和个人配置。两个反查方案由主方案依赖引入，不需要勾选。请勿将新文件放在 build 中。

可给测试脚本传入已有上游 ZIP 的绝对路径，验证正确文件、损坏文件和缺失文件三条路径。测试不会把该文件放进输出包。

```bash
WANXIANG_ZIP=/path/to/rime-wanxiang-zrm-fuzhu.zip tests/check.sh dist/rime-wardrobe-debug.apk
```

## 签名与发布

调试签名位置为用户的 XDG_STATE_HOME/rime-wardrobe/debug.keystore，未设置时使用 ~/.local/state/rime-wardrobe。CI 测试版签名不保证跨构建一致。不要把调试版标为正式版。

正式版由维护者使用自己的发布证书。设置 WARDROBE_KEYSTORE 指向仓库之外的密钥文件，WARDROBE_ALIAS 指定别名，运行 ./build.sh release 并按提示输入密码，再运行 tests/check.sh dist/rime-wardrobe-release.apk。不要把密钥、密码或本机配置提交到 Git。

发布前请在目标 Android 版本上验证新装、旧目录合并、权限拒绝、网络失败、圆体和宠物图标、全双拼及语法模型更新。记录签名证书摘要。发布 APK 和主题包时在同一下载位置附上该次构建的完整对应源码、绘图脚本、许可和构建说明。源码可由 git archive --format=zip -o dist/source.zip HEAD 生成。若引入新素材，先更新 NOTICE.md 和分发包中的许可。日常 CI 只生成测试构件。推送版本标签时，发布任务核验已签名 APK 后创建 GitHub Release。

公开版从 1.0 开始编号，Android 内部 versionCode 延续此前测试计数。发布证书 SHA-256 为 e4f1933a63ac4434beb4ec75870ad52fba96d2f5db4e3ac90e3861546d01af95。
发布前将签名后的文件以 releases/rime-wardrobe-版本号.apk 的形式明确加入 Git，源码归档通过 export-ignore 排除它。推送 v 开头的标签会运行发布工作流。若需重试，可手动指定标签，或更新 main 分支的 releases/request.txt（首行为标签）。工作流切回该标签，核对签名、版本、资源和主题包后上传，不读取发布私钥。

## 茶狐动态版

在仓库根目录执行 bash tests/kitsune.sh 可检查 JS 语法、生成 dist/fcitx5-kitsune-animated.zip 并模拟安装及卸载。需要 Bash、Node.js、Python 3、unzip。可选用 Python 3 的 gi、Rsvg 与 Cairo 运行 tools/kitsune/render.py 重新绘制，使用 GJS 和 FFmpeg 运行 bash tools/kitsune/preview.sh 更新预览。
