# 万象衣橱 · Rime Wardrobe

社区独立项目，与万象拼音、同文输入法和 Fcitx 无官方隶属关系。
2026-12-29 整理。维护者可授权的程序、绘图脚本、原创美术和主题改动按 GPL-3.0-or-later 提供，详见 LICENSE。第三方内容保留各自许可。

## 同文输入法
vendor/trime/trime.yaml 来自 Rime community，2015–2024，作者 osfans，GPL-3.0-or-later。
https://github.com/osfans/trime/blob/ff80cc053dc88b41c561c92f0f12497bfdff618c/app/src/main/assets/shared/trime.yaml
仓库模板去除了未使用的原配色。生成的 11 款主题在此基础上调整配色、尺寸、数字行、字体、双拼提示、手势和工具面板，按同一许可提供。早期设计参考 amzxyz 的简纯+，社区版未附带该文件。

## 万象拼音
schemas/wanxiang*.schema.yaml 基于 amzxyz 及万象贡献者的 v18.4.3 自然码辅助版，按该版本仓库 CC BY 4.0 保留署名与许可。改动包括新增全拼方案、分离拆字反查索引、方案依赖和双向快捷键。保留原注释与作者信息。
https://github.com/amzxyz/rime-wanxiang/releases/tag/v18.4.3
https://github.com/amzxyz/rime-wanxiang/blob/a163bd276ce96b569d9b3b76402460dd68f6ae26/LICENSE
https://creativecommons.org/licenses/by/4.0/
完整发布包、词库、Lua、OpenCC 数据和可选语法模型由用户操作后从上游获取，未打进本项目的分发包。各自许可由上游声明决定，项目不对这些外部文件重新授权。

## 字体
Cloud Mist Round 由 Comfortaa 可变字体固定为 650 字重并更名，保留 SIL OFL 1.1。
Copyright 2011 The Comfortaa Project Authors (https://github.com/alexeiva/comfortaa), with Reserved Font Name "Comfortaa".
https://github.com/google/fonts/tree/main/ofl/comfortaa
许可全文见 Comfortaa-OFL.txt。字体许可不延伸至整个应用。

## 美术
茶狐和移动端插图使用本项目绘图脚本。云雾蓝、奶糖小队参考用户提供的配色与风格，未附带参考截图或提取原平台素材。项目的自有代码、插画和说明由 AI 根据维护者的需求生成和调整。第三方商标属于各自权利人。

茶狐动态扩展及其绘图源码按 GPL-3.0-or-later 发布。GNOME Shell 和 Kimpanel 由用户另行安装，未打包分发。
