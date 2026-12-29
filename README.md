# 一起试试 · Try Together

在 DeepSeek Harness（DSH）里，和 AI 一起读书、写作、画画。说出想法，补充细节，让 AI 记住你的偏好。六个插件都能单独安装。

## 安装

**在 DSH 里添加索引源**　打开「插件 → 发现 → 添加索引源」，在「源地址」填入以下地址之一，其他字段留空。看不到「发现」时，先在「插件 → 实验性插件」开启「自定义插件索引」。

**国内推荐 · Gitee**　需要本机已安装 Git。复制完整地址，包括开头的 `git+`。

```text
git+https://gitee.com/chosenecho/try-together.git
```

**GitHub**　两个源提供相同的正式版本，选一个即可。已用写作测试源的用户可在「索引源」中移除带 `ref=install-test` 的旧地址。

```text
https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json
```

**让 AI 安装**　复制下面这句话，按需替换插件名。[GitHub 备用指引](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/install-ai.md)

```text
请用 Git 浅克隆 https://gitee.com/chosenecho/try-together.git，按 document/install-ai.md 在 DSH 添加 Gitee 索引源并安装「一起写作」。
```

## 开始使用

| 想做什么 | 选哪个插件 | 装好后试一下 |
| --- | --- | --- |
| 让 AI 记得我的习惯 | <img src="https://raw.githubusercontent.com/ChosenEcho/memory-together/main/icons/icon.png" width="28" height="28" alt=""> [一起记忆](https://github.com/ChosenEcho/memory-together#readme) | 告诉它「我习惯先看结论」，过几轮到设置页查看记忆。 |
| 看懂一段 PDF | <img src="https://raw.githubusercontent.com/ChosenEcho/read-together/main/icons/icon.png" width="28" height="28" alt=""> [一起阅读](https://github.com/ChosenEcho/read-together#readme) | 选一段正文，点「引用」，再问「这段的依据是什么？」 |
| 和 AI 轮流改稿 | <img src="https://raw.githubusercontent.com/ChosenEcho/write-together/main/icons/icon.png" width="28" height="28" alt=""> [一起写作](https://github.com/ChosenEcho/write-together#readme) | 让 AI 起草一篇游记。自己改第一段，再请它按你的语气续写。 |
| 把草图画完整 | <img src="https://raw.githubusercontent.com/ChosenEcho/draw-together/main/icons/icon.png" width="28" height="28" alt=""> [一起画画](https://github.com/ChosenEcho/draw-together#readme) | 让 AI 打开画布。画个圆，再说「把这个圆画成西瓜」。 |
| 说清楚想要什么 | <img src="https://raw.githubusercontent.com/ChosenEcho/dsh-clarify/main/icon.svg" width="28" height="28" alt=""> [一起说清](https://github.com/ChosenEcho/dsh-clarify#readme) | 输入「帮我做一个读书计划」，点「澄清」，按需回答，再检查草稿。 |
| 把口述变成草稿 | <img src="https://raw.githubusercontent.com/ChosenEcho/dsh-local-dictation/main/icon.svg" width="28" height="28" alt=""> [一起听写](https://github.com/ChosenEcho/dsh-local-dictation#readme) | 在 Windows x64 Desktop 按 `Ctrl+M`，按提示准备模型，再开麦。 |

一起听写限 Windows x64 Desktop，首次需下载约 615 MB 模型。听写整理和澄清可能在发送消息前就把文字交给模型。使用辅助模型时，整理文字的提供方可能与对话不同。[数据与隐私](document/privacy.md) · [常见问题](document/faq.md)

[![一起试试 · 周末读书会实机演示](document/showcase/cover.png)](document/showcase/README.md)

[下载 79 秒合辑](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/together.mp4) · [首次系列发布](document/releases/series-2026-12-27.md) · [分享文案与素材包](document/share.md) · [反馈与维护](document/feedback.md)

## 试一次从口述到成稿

想给读书会写一封邀请信，可以从任意一步开始。

1. **说出来。** 用一起听写口述「周六下午，想约朋友聊一本最近读过的书」。主动停止，核对整理后的日期和措辞。
2. **补细节。** 点一起说清的「澄清」。如果被问到地点或参与方式，选定合适的答案，也可以跳过。点「更新草稿」后检查文字。
3. **一起改。** 加一句「请用一起写作打开这封邀请信」，自己发送。打开文稿后改几句，确认文件名并保存。

听写和澄清共用 DSH 输入框。你也可以直接打字，或只用其中一个插件。它们不会替你发送聊天消息。

## 插件与仓库

每个插件独立发版。

| 插件 | 仓库 | 源码包名 |
| --- | --- | --- |
| 一起记忆 · Memory Together | [memory-together](https://github.com/ChosenEcho/memory-together) | `dsh-memory-together` |
| 一起阅读 · Read Together | [read-together](https://github.com/ChosenEcho/read-together) | `dsh-reading-together` |
| 一起写作 · Write Together | [write-together](https://github.com/ChosenEcho/write-together) | `dsh-writing-together` |
| 一起画画 · Draw Together | [draw-together](https://github.com/ChosenEcho/draw-together) | `dsh-drawing-together` |
| 一起说清 · Clarify Together | [dsh-clarify](https://github.com/ChosenEcho/dsh-clarify) | `dsh-clarify-together` |
| 一起听写 · Dictate Together | [dsh-local-dictation](https://github.com/ChosenEcho/dsh-local-dictation) | `dsh-voice-input-together` |

## 在研与候选

一起逛仍在开发。其他设想见[候选产品](document/candidate-products.md)。

## 开发与维护

[文档导航](document/README.md) · [产品需求](document/product-requirements.md) · [开发规范](document/development-guidelines.md) · [界面规范](document/interface-guidelines.md) · [接入插件](document/onboarding.md) · [错误记录](document/error-log.md) · [发布状态](document/release-status.md)

各插件的 `docs/README.md` 收录需求、实现和验证方法。按各仓 `docs/testing.md` 准备环境后运行 `npm run regression`。默认检查 L0–L2，真实宿主和模型专项自选。

[MITNC-1.1（No Capture）](LICENSE)
