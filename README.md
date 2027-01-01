# 一起试试 · Try Together

**有件事一直想试试？可以从你最感兴趣的那一点开始。**

读到一句喜欢的话，想找人聊聊那个用得妙的字。脑子里有个故事，想看看换个结尾会怎样。或者，今天只想随手画几笔，看看 AI 会把它们接成什么。

一起试试是为 DeepSeek Harness（DSH）做的十三个插件。你可以和 AI 看同一页书、改同一篇稿子、画同一张画。想省事，就把整件事交给它。哪一处想自己来，动手改完，再让它接着做。

[选一个插件](#开始使用) · [看实机演示](document/showcase/README.md) · [我们为什么做一起试试](document/product-vision.md)

**[下载离线体验版](https://github.com/ChosenEcho/try-together/releases/download/studio-2027-01-01/TryTogether-Studio-2027-01-01.zip)**　给一段骑车上桥的画面配乐，挪动书房里的椅子，或给两段摆动录像计时。解压后打开 `index.html`。[七种动手体验和三份文字示例](document/studio/README.md)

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

十三个插件都能单独安装。**一起音乐、一起看世界、一起设计、一起摄影、一起实验、一起玩、一起考察正在测试中**，支持 DSH `0.4.0-rc.2`。在「发现」里按下表的中文名搜索，点「安装」。

| 想做什么 | 选哪个插件 | 装好后试一下 |
| --- | --- | --- |
| 聊聊书里的一个字 | <img src="https://raw.githubusercontent.com/ChosenEcho/read-together/main/icons/icon.png" width="28" height="28" alt=""> [一起阅读](https://github.com/ChosenEcho/read-together#readme) | 打开正文可正常提取的 PDF，选中原文，点「引用」，问「这里换个字，味道会变吗？」 |
| 给故事换个结尾 | <img src="https://raw.githubusercontent.com/ChosenEcho/write-together/main/icons/icon.png" width="28" height="28" alt=""> [一起写作](https://github.com/ChosenEcho/write-together#readme) | 自己写最后一句，请 AI 改前一段，让故事自然地走到这里。 |
| 从几笔草图开始 | <img src="https://raw.githubusercontent.com/ChosenEcho/draw-together/main/icons/icon.png" width="28" height="28" alt=""> [一起画画](https://github.com/ChosenEcho/draw-together#readme) | 在画布上画一道弧线，说「就着这条线画一座桥，桥底留够一条小船通过」。 |
| 给一段画面配乐 | <img src="https://raw.githubusercontent.com/ChosenEcho/music-together/main/icons/icon.png" width="28" height="28" alt=""> [一起音乐](https://github.com/ChosenEcho/music-together#readme) **测试中** | 「写一段骑车上桥的旋律。」试听后，自己改一拍，请 AI 只接着写结尾。 |
| 沿一条河走到海边 | <img src="https://raw.githubusercontent.com/ChosenEcho/world-together/main/icons/icon.png" width="28" height="28" alt=""> [一起看世界](https://github.com/ChosenEcho/world-together#readme) **测试中** | 在奥里克选一段河道，问「从这里往下游走，会在哪里入海？」 |
| 试摆房间和工作台 | <img src="https://raw.githubusercontent.com/ChosenEcho/design-together/main/icons/icon.png" width="28" height="28" alt=""> [一起设计](https://github.com/ChosenEcho/design-together#readme) **测试中** | 把椅子挪到自己喜欢的位置，再问「现在柜门能开到底吗？」 |
| 挑一组照片 | <img src="https://raw.githubusercontent.com/ChosenEcho/photography-together/main/icons/icon.png" width="28" height="28" alt=""> [一起摄影](https://github.com/ChosenEcho/photography-together#readme) **测试中** | 把重拍的两张并排放大，选出你想留下的那一张。 |
| 复核摆动录像 | <img src="https://raw.githubusercontent.com/ChosenEcho/experiment-together/main/icons/icon.png" width="28" height="28" alt=""> [一起实验](https://github.com/ChosenEcho/experiment-together#readme) **测试中** | 对照两次摆动，把其中一次过线的位置移一帧，看看结果变了多少。 |
| 逛雾港夜市 | <img src="https://raw.githubusercontent.com/ChosenEcho/play-together/main/icons/icon.png" width="28" height="28" alt=""> [一起玩](https://github.com/ChosenEcho/play-together#readme) **测试中** | 和 AI 讨价还价，或从上次报价分出另一局，换个开价试试。 |
| 翻老照片，核对不同说法 | <img src="https://raw.githubusercontent.com/ChosenEcho/investigate-together/main/icons/icon.png" width="28" height="28" alt=""> [一起考察](https://github.com/ChosenEcho/investigate-together#readme) **测试中** | 把照片和口述放在一起。可以只收藏，也能沿着一条推断找回原来圈出的细节。 |
| 让 AI 逐渐了解我的偏好 | <img src="https://raw.githubusercontent.com/ChosenEcho/memory-together/main/icons/icon.png" width="28" height="28" alt=""> [一起记忆](https://github.com/ChosenEcho/memory-together#readme) | 聊聊你喜欢怎样读书。在设置里查看记忆，发现不准确的地方，回到对话里请 AI 更正。 |
| 把想法说得更具体 | <img src="https://raw.githubusercontent.com/ChosenEcho/dsh-clarify/main/icon.svg" width="28" height="28" alt=""> [一起说清](https://github.com/ChosenEcho/dsh-clarify#readme) | 输入「帮我写一封读书会邀请」，点「澄清」，挑想回答的问题，检查更新后的草稿。 |
| 把口述变成草稿 | <img src="https://raw.githubusercontent.com/ChosenEcho/dsh-local-dictation/main/icon.svg" width="28" height="28" alt=""> [一起听写](https://github.com/ChosenEcho/dsh-local-dictation#readme) | 在 Windows x64 Desktop 按 `Ctrl+M`，按提示准备模型，再开麦。 |

一起听写限 Windows x64 Desktop，首次需下载约 615 MB 模型。听写整理和澄清可能在发送消息前就把文字交给模型。使用辅助模型时，整理文字的提供方可能与对话不同。[数据与隐私](document/privacy.md) · [常见问题](document/faq.md)

[![一起试试 · 周末读书会实机演示](document/showcase/cover.png)](document/showcase/README.md)

[下载 79 秒合辑](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/together.mp4) · [首次系列发布](document/releases/series-2026-12-27.md) · [分享文案与素材包](document/share.md) · [反馈与维护](document/feedback.md)

## 在河边，试三件小事

**读一句。** 打开[两页选文](document/showcase/riverside.pdf)，翻到第二页《水里的桥》。

> 河水把一座桥，慢慢读成了两座。

如果写成「照成了两座」，你更喜欢哪一句？选中原文，和 AI 聊聊。

**改一句。** [另一篇同题短文](document/showcase/riverside.txt)里，孩子在桥下放落叶，看哪一片先过桥。结尾是「我也挑了一片叶子，蹲下来，等他喊开始」。把它换成「天快黑了，我也该回家了」，再请 AI 写出第三种结尾。

**画一笔。** 看看[这幅河边插图](document/showcase/riverside.svg)。如果由你来画，会把小船放在哪儿？可以让 AI 先画出河面和远山，把船留给自己。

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
| 一起音乐 · Music Together | [music-together](https://github.com/ChosenEcho/music-together) | `dsh-music-together` |
| 一起看世界 · Explore Together | [world-together](https://github.com/ChosenEcho/world-together) | `dsh-world-together` |
| 一起设计 · Design Together | [design-together](https://github.com/ChosenEcho/design-together) | `dsh-design-together` |
| 一起摄影 · Photography Together | [photography-together](https://github.com/ChosenEcho/photography-together) | `dsh-photography-together` |
| 一起实验 · Experiment Together | [experiment-together](https://github.com/ChosenEcho/experiment-together) | `dsh-experiment-together` |
| 一起玩 · Play Together | [play-together](https://github.com/ChosenEcho/play-together) | `dsh-play-together` |
| 一起考察 · Investigate Together | [investigate-together](https://github.com/ChosenEcho/investigate-together) | `dsh-investigate-together` |
| 一起说清 · Clarify Together | [dsh-clarify](https://github.com/ChosenEcho/dsh-clarify) | `dsh-clarify-together` |
| 一起听写 · Dictate Together | [dsh-local-dictation](https://github.com/ChosenEcho/dsh-local-dictation) | `dsh-voice-input-together` |

## 在研与候选

一起逛仍在开发。音乐、看世界和设计已有独立插件。[离线体验版](document/studio/README.md)保留了最初的十个方向，想给摆动录像计时、对照相片或试一场交易，也可以从那里开始。[查看设计与验证记录](document/candidate-products.md)。

## 开发与维护

[文档导航](document/README.md) · [产品需求](document/product-requirements.md) · [开发规范](document/development-guidelines.md) · [界面规范](document/interface-guidelines.md) · [接入插件](document/onboarding.md) · [错误记录](document/error-log.md) · [发布状态](document/release-status.md)

各插件的 `docs/README.md` 收录需求、实现和验证方法。按各仓 `docs/testing.md` 准备环境后运行 `npm run regression`。默认检查 L0–L2，真实宿主和模型专项自选。

[MITNC-1.1（No Capture）](LICENSE)
