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

请按各仓安装说明和[插件索引](https://github.com/ChosenEcho/dsh-plugin-index)选择已发布的版本。上表列出源码包名。一起说清和一起听写更换了包名，需要手动迁移。

- **一起说清**沿用原「澄清需求」仓库，从 [2.0.0](https://github.com/ChosenEcho/dsh-clarify/releases/tag/v2.0.0) 起替代旧包 `dsh-clarify`。
- **一起听写**沿用原「本地听写」仓库，从 [0.3.0](https://github.com/ChosenEcho/dsh-local-dictation/releases/tag/v0.3.0) 起替代旧包 `dsh-local-dictation`。

升级时按对应仓库的迁移说明备份并停用旧包，再切换到新包。**同一插件不要同时安装新旧两版。**

## 在研与候选

- **一起逛**正在开发，涉及 DSH 与浏览器扩展。
- [候选产品](document/candidate-products.md)单独记录尚在讨论的想法。

## 开发与维护

[文档与目录导航](document/README.md) · [开发规范](document/development-guidelines.md) · [界面规范](document/interface-guidelines.md) · [接入已有插件](document/onboarding.md)

正式插件从各仓的 `docs/README.md` 找需求、实现、测试与历史资料。按 `docs/testing.md` 准备环境，在该仓运行 `npm run regression`。只要求 L0–L2，真实宿主和真实模型均可自选。总仓自检和旧工具的用途见[目录导航](document/README.md)。
