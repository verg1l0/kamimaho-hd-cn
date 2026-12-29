# ![纸上的魔法使 · Steam 高清版简中精校补丁](docs/images/cover.svg)

**下载 v1.0.1**　[鲲站直链（ZIP）](https://dl.imoe.uk/moyu/57dca7b7-b192-4edb-be2a-11a73d87e781.zip)　·　[GitHub 原包（ZIP）](https://github.com/verg1l0/kamimaho-hd-cn/releases/download/v1.0.1/Kamimaho-HD-CN-1.0.1-XP3.zip)

任选一个下载即可。鲲站包解压后多一层文件夹，里面的补丁和说明与 GitHub 原包完全相同。若直链失效，可从[鲲站资源页](https://www.moyu.moe/resource/36317)获取。

[安装与卸载](docs/installation.md)　·　[校验工具](tools/README.md)　·　[更新记录](CHANGELOG.md)　·　[问题反馈](https://github.com/verg1l0/kamimaho-hd-cn/issues/new/choose)

这是《纸上的魔法使》的非官方简中精校补丁。以日文 1.6 版剧本为准，参考高清版官方中文和活字同好会的民间译文，逐句校订了 **47 章、44,521 条正文**。保留高清版原有的画面、语音和图片选项。

## 如何安装

需要 [Steam 高清简中正式版](https://store.steampowered.com/app/3771230?l=schinese)和对应的官方 **18+ DLC**。只用复制一个文件，无须运行安装器。

1. 完全退出游戏。在 Steam 库里右键游戏，选「管理 → 浏览本地文件」。
2. [核对游戏和 DLC 版本](docs/installation.md#核对文件)。打开游戏的 `arc` 文件夹，确认里面有 `patch.xp3`。如果已有 `patch2.xp3` 或其他编号补丁，**请勿覆盖**，先看[升级与冲突](docs/installation.md#升级与冲突)。
3. 解压 ZIP，找到里面的 `arc` 文件夹。只把其中的 `patch2.xp3` 复制到游戏已有的 `arc` 文件夹，保留原有的 `patch.xp3`。
4. 从 Steam 启动游戏。标题菜单右下角出现 **「简中精校版 v1.0.1」**，就说明补丁已加载。

<img src="docs/images/version.png" alt="按标题脚本渲染的位置示意，版本号在退出按钮下方" width="390">

*标识位置示意，按标题脚本渲染。*　[没有看到标识？](docs/installation.md#确认安装)

卸载时退出游戏，核对文件后只移走本补丁的 `arc/patch2.xp3`。请保留原存档，首次使用建议在空位试存、读档。已离线核对全篇脚本及默认排版，尚未在 Steam 客户端全面验证旧档和所有路线。

## 精校时在意的事

日语对话里常常省去主语。翻成中文时，有时需要补清谁在对谁说话，有时却得把话留在半句，免得比原文早一步揭晓答案。前后反复出现的句子也会放在一起读，保留它们之间的呼应。

<details>
<summary>举个例子，同一句话可以有几种读法？</summary>

以下是为说明译法自拟的例句，不含游戏剧情。

| 日文 | 场合 | 译法 |
| --- | --- | --- |
| もういいよ。 | 捉迷藏时回应「藏好了吗」 | 藏好啦！ |
| もういいよ。 | 听到对方一次又一次地道歉 | 好了，别再道歉了。 |
| もう、いいよ。 | 话说到一半，忽然不想争了 | ……算了。 |

同一个「いい」可以是答应，也可以是叫停。决定怎么落笔的，往往是前一句话，以及说话人有没有停顿。

</details>

本项目使用 AI 参与逐句校订、重译和复核，并通过程序检查姓名栏、注音、换行、语音位置与脚本跳转。读到不自然的地方，欢迎指出来。

## 反馈与致谢

[指出译文问题](https://github.com/verg1l0/kamimaho-hd-cn/issues/new?template=translation.yml)　·　[报告安装或运行问题](https://github.com/verg1l0/kamimaho-hd-cn/issues/new?template=technical.yml)

反馈会公开显示。请在标题中避开剧透，把必要的上下文放在正文的折叠区。请勿上传游戏文件、存档或个人信息。

感谢 UGUISUKAGURA、官方中文团队与活字同好会。原作、图片及各版译文的权利归各自权利人所有。请支持正版。仓库中的 [离线校验工具](tools/README.md) 单独以 [MIT 许可证](tools/LICENSE) 开源，许可范围不含补丁、图片或剧本。
