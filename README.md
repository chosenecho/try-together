# 一起试试 · Try Together

**有个想法，就一起试试。**

「一起试试」是专为 DeepSeek Harness 开发的个人实践插件系列。这里收录让用户与 AI 一起做一件具体事情的插件。想写一首歌、读懂一本书，或者记录家乡的变化，都可以从一句话开始。

**共同设计原则**　用户说出想做的事，AI 负责把相关作品和工具带到眼前。用户可以通过对话操作作品，随时自己动手，也可以在发送前先听写或澄清草稿。见[系列产品需求](document/product-requirements.md)。

## 开始使用

当前源码支持 DeepSeek Harness `0.3.0-rc.1` 至 `0.3.0-rc.5`，开发基准为 `0.3.0-rc.4`。通过插件索引安装时，以对应发布包的版本要求为准。

六个正式插件均可独立使用。一起听写目前仅支持 Windows x64 Desktop。

| 插件 | 仓库 | 源码包名 |
| --- | --- | --- |
| 一起记忆 · Memory Together | [memory-together](https://github.com/ChosenEcho/memory-together) | `dsh-memory-together` |
| 一起阅读 · Read Together | [read-together](https://github.com/ChosenEcho/read-together) | `dsh-reading-together` |
| 一起写作 · Write Together | [write-together](https://github.com/ChosenEcho/write-together) | `dsh-writing-together` |
| 一起画画 · Draw Together | [draw-together](https://github.com/ChosenEcho/draw-together) | `dsh-drawing-together` |
| 一起说清 · Clarify Together | [dsh-clarify](https://github.com/ChosenEcho/dsh-clarify) | `dsh-clarify-together` |
| 一起听写 · Dictate Together | [dsh-local-dictation](https://github.com/ChosenEcho/dsh-local-dictation) | `dsh-voice-input-together` |

[正式产品与职责](document/product-requirements.md#正式产品) · [听写和澄清如何配合](document/product-requirements.md#输入与表达)

### 安装与升级

在 DSH 插件发现页添加 `https://chosenecho.github.io/dsh-plugin-index/index.json`，按名称选择插件。详见[安装步骤和正式版本](https://github.com/ChosenEcho/dsh-plugin-index#readme)。每个插件独立发版，安装前请核对兼容范围。

如果已经使用表中的新包名，可按原包更新。以下旧包需要手动迁移。

- **一起写作**原包名 `dsh-writing`，请先保存和备份文稿，参阅[升级说明](https://github.com/ChosenEcho/write-together#从旧版升级)。
- **一起阅读**原包名 `dsh-reading`，请保留工作区 PDF 和 `.dsh-reading-bookmarks.json`，参阅[升级说明](https://github.com/ChosenEcho/read-together#readme)。
- **一起画画**从 [0.5.0](https://github.com/ChosenEcho/draw-together/releases/tag/v0.5.0) 起替代旧包 `dsh-drawing`。请先保存画布，保留工作区的 SVG 和本地绘画数据。

- **一起说清**沿用原「澄清需求」仓库，从 [2.0.0](https://github.com/ChosenEcho/dsh-clarify/releases/tag/v2.0.0) 起替代旧包 `dsh-clarify`。
- **一起听写**沿用原「本地听写」仓库，从 [0.3.0](https://github.com/ChosenEcho/dsh-local-dictation/releases/tag/v0.3.0) 起替代旧包 `dsh-local-dictation`。

升级时按各仓说明备份数据和配置，停用并移除旧包，在同一配置中安装新包，重启后检查作品。**同一插件不要同时安装新旧两版。**

**一起记忆**独立存储记忆。请先停用旧的 `dsh-explore-together`，保留其数据。一起记忆不会自动迁移、读取或删除旧 Explore 数据。

## 在研与候选

- **一起逛**正在开发，涉及 DSH 与浏览器扩展。
- [候选产品](document/candidate-products.md)单独记录尚在讨论的想法。

## 开发与维护

[文档与目录导航](document/README.md) · [开发规范](document/development-guidelines.md) · [界面规范](document/interface-guidelines.md) · [接入已有插件](document/onboarding.md) · [错误记录](document/error-log.md) · [发布状态检查](document/release-status.md)

正式插件从各仓的 `docs/README.md` 找需求、实现、测试与历史资料。按 `docs/testing.md` 准备环境，在该仓运行 `npm run regression`。只要求 L0–L2，真实宿主和真实模型均可自选。总仓自检和旧工具的用途见[目录导航](document/README.md)。
