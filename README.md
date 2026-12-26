# 一起试试 · Try Together

[![一起试试 · 周末读书会实机演示](document/showcase/cover.png)](document/showcase/README.md)

**有个想法，就一起试试。**　[看六个插件的实机演示](document/showcase/README.md) · [下载 79 秒合辑](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/together.mp4)

在 DeepSeek Harness（DSH）里，你可以一边读 PDF 一边问，和 AI 轮流写一篇文章，或在同一张画布上接着画。想法还没成形时，先说几句，再把需求补清楚。六个插件都能单独使用。

[安装指南](document/install.md) · [数据与隐私](document/privacy.md) · [常见问题](document/faq.md) · [反馈问题](https://github.com/ChosenEcho/try-together/issues/new/choose)

[首次系列发布](document/releases/series-2026-12-27.md) · [分享文案与素材包](document/share.md) · [反馈与维护](document/feedback.md)

## 开始使用

| 想做什么 | 选哪个插件 | 装好后试一下 |
| --- | --- | --- |
| 让 AI 记得我的习惯 | <img src="https://raw.githubusercontent.com/ChosenEcho/memory-together/main/icons/icon.png" width="28" height="28" alt=""> [一起记忆](https://github.com/ChosenEcho/memory-together#readme) | 告诉它「我习惯先看结论」，过几轮到设置页查看记忆。 |
| 看懂一段 PDF | <img src="https://raw.githubusercontent.com/ChosenEcho/read-together/main/icons/icon.png" width="28" height="28" alt=""> [一起阅读](https://github.com/ChosenEcho/read-together#readme) | 选一段正文，点「引用」，再问「这段的依据是什么？」 |
| 和 AI 轮流改稿 | <img src="https://raw.githubusercontent.com/ChosenEcho/write-together/main/icons/icon.png" width="28" height="28" alt=""> [一起写作](https://github.com/ChosenEcho/write-together#readme) | 让 AI 起草一篇游记。自己改第一段，再请它按你的语气续写。 |
| 把草图画完整 | <img src="https://raw.githubusercontent.com/ChosenEcho/draw-together/main/icons/icon.png" width="28" height="28" alt=""> [一起画画](https://github.com/ChosenEcho/draw-together#readme) | 让 AI 打开画布。画个圆，再说「把这个圆画成西瓜」。 |
| 说清楚想要什么 | <img src="https://raw.githubusercontent.com/ChosenEcho/dsh-clarify/main/icon.svg" width="28" height="28" alt=""> [一起说清](https://github.com/ChosenEcho/dsh-clarify#readme) | 输入「帮我做一个读书计划」，点「澄清」，按需回答，再检查草稿。 |
| 把口述变成草稿 | <img src="https://raw.githubusercontent.com/ChosenEcho/dsh-local-dictation/main/icon.svg" width="28" height="28" alt=""> [一起听写](https://github.com/ChosenEcho/dsh-local-dictation#readme) | 在 Windows x64 Desktop 按 `Ctrl+M`，按提示准备模型，再开麦。 |

### 安装与升级

1. 在 DSH 设置的「实验性插件」里启用「自定义插件索引」。
2. 打开「插件 → 发现 → 添加索引源」，复制下面的地址并添加。
3. 搜索上表中的中文名称，核对来源与兼容范围，安装并启用。完整重启 DSH。

```text
https://chosenecho.github.io/dsh-plugin-index/index.json
```

当前发行版声明支持 DSH `0.3.0-rc.1` 至 `0.3.0-rc.5`。一起听写仅支持 **Windows x64 Desktop**，首次下载语音模型约 615 MB。使用远程模型时，听写整理和澄清可能在你发送聊天消息前把文字交给模型。[先了解哪些内容会发出去](document/privacy.md)。

[找不到「发现」](document/faq.md#看不到发现) · [更新或迁移](document/install.md#更新与迁移) · [停用、卸载和回退](document/install.md#停用与卸载)

<details>
<summary>已安装旧插件？先核对包名和要备份的内容</summary>

同名包可按[更新步骤](document/install.md#更新与迁移)处理。以下五个包曾更名。请先保存作品并备份，确认新包可用后停用并卸载旧包，再在同一配置中安装新包。不要同时启用新旧两包。

- **一起写作**　旧包 `dsh-writing`。先给未命名草稿取名并保存，备份文稿。
- **一起阅读**　旧包 `dsh-reading`。保留 PDF 和 `.dsh-reading-bookmarks.json`。
- **一起画画**　旧包 `dsh-drawing`。先保存 SVG，保留原工作区和本地绘画数据。
- **一起说清**　旧包 `dsh-clarify`。复制还没发出的草稿，移除旧包和重复的本地副本。
- **一起听写**　旧包 `dsh-local-dictation`。卸载前先把模型和下载中的文件备份到插件目录以外。

**一起记忆**与旧 `dsh-explore-together` 分开存储。先停用 Explore 并保留原数据。一起记忆不会自动读取、迁移或删除旧记忆。

</details>

## 试一次从口述到成稿

想给读书会写一封邀请信，可以从任意一步开始。

1. **说出来。** 用一起听写口述「周六下午，想约朋友聊一本最近读过的书」。主动停止，核对整理后的日期和措辞。
2. **补细节。** 点一起说清的「澄清」。如果被问到地点或参与方式，选定合适的答案，也可以跳过。点「更新草稿」后检查文字。
3. **一起改。** 加一句「请用一起写作打开这封邀请信」，自己发送。打开文稿后改几句，确认文件名并保存。

听写和澄清共用 DSH 输入框。你也可以直接打字，或只用其中一个插件。它们不会替你发送聊天消息。

## 插件与仓库

下面的包名可用来核对安装身份。每个插件独立发版，具体版本见[正式索引](https://github.com/ChosenEcho/dsh-plugin-index#readme)。

| 插件 | 仓库 | 源码包名 |
| --- | --- | --- |
| 一起记忆 · Memory Together | [memory-together](https://github.com/ChosenEcho/memory-together) | `dsh-memory-together` |
| 一起阅读 · Read Together | [read-together](https://github.com/ChosenEcho/read-together) | `dsh-reading-together` |
| 一起写作 · Write Together | [write-together](https://github.com/ChosenEcho/write-together) | `dsh-writing-together` |
| 一起画画 · Draw Together | [draw-together](https://github.com/ChosenEcho/draw-together) | `dsh-drawing-together` |
| 一起说清 · Clarify Together | [dsh-clarify](https://github.com/ChosenEcho/dsh-clarify) | `dsh-clarify-together` |
| 一起听写 · Dictate Together | [dsh-local-dictation](https://github.com/ChosenEcho/dsh-local-dictation) | `dsh-voice-input-together` |

## 在研与候选

一起逛仍在开发，暂未收录进正式索引。其他设想见[候选产品](document/candidate-products.md)。

## 开发与维护

[文档导航](document/README.md) · [产品需求](document/product-requirements.md) · [开发规范](document/development-guidelines.md) · [界面规范](document/interface-guidelines.md) · [接入插件](document/onboarding.md) · [错误记录](document/error-log.md) · [发布状态](document/release-status.md)

各插件的 `docs/README.md` 收录需求、实现和验证方法。按各仓 `docs/testing.md` 准备环境后运行 `npm run regression`。默认检查 L0–L2，真实宿主和模型专项自选。
