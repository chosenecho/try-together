# 周末读书会 · 六个插件实机演示

[系列首页](../../README.md) · [AI 安装指引](../install-ai.md) · [数据与隐私](../privacy.md) · [下载 79 秒合辑](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/together.mp4)

![一起试试，周末读书会](cover.png)

发一封邀请，写一篇小文，和朋友一起读。下面三组练习可以分开试，点图片能看完整界面。

- **准备邀请**　[一起听写](#一起听写) → [一起说清](#一起说清)
- **制作读物**　[一起写作](#一起写作) → [一起画画](#一起画画)
- **共读与回顾**　[一起阅读](#一起阅读) → [一起记忆](#一起记忆)

> 画面来自 Windows x64 上的 DSH Desktop 0.3.0-rc.4，六个正式包共同安装在隔离配置中。视频用真实操作截图分步展示，带中文字幕，无声，播放节奏经过调整。听写用合成语音和真实本机 X-ASR 识别。为复现同一组示例，对话、整理及工具指令由脚本提供，操作和文件保存由实际插件执行。演示中的模型名称、权限设置和生成内容仅供示例。

## 一起听写

[下载 21 秒演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/voice.mp4) · [查看使用说明](https://github.com/ChosenEcho/dsh-local-dictation#readme)

**先把活动说出来，改口也不用重录。** 在 Windows x64 的 DSH Desktop 里，把光标放在输入框，按 `Ctrl+M`。首次使用请按提示准备模型并确认整理权限。出现波形后试着说下面这句话。

> 帮我写一份周末读书会的邀请，时间定在周六，不对，还是周日下午三点，地点在河边书店。

再按一次 `Ctrl+M`，核对时间是不是周日下午三点。想检查原话，可以点「恢复原文」。继续下一步时，请保留或重新填入核对过的时间和地点。

| 本地识别口述 | 整理后的草稿 | 恢复改口前后的原话 |
| --- | --- | --- |
| [![本地识别口述](voice-text.png)](voice-text.png) | [![整理后的草稿](voice-ready.png)](voice-ready.png) | [![恢复改口前后的原话](voice-restore.png)](voice-restore.png) |

## 一起说清

[下载 21 秒演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/clarify.mp4) · [查看使用说明](https://github.com/ChosenEcho/dsh-clarify#readme)

**邀请谁，到了现场一起做什么？** 把下面的文字放在输入框里，点「澄清」。

> 帮我写一份周末读书会邀请，时间是周日下午三点，地点在河边书店。

在示例中，先选「第一次参加的新朋友」，再勾选朗读和交换旧书，补充「语气轻松，像给朋友留言」。点「更新草稿」，检查时间、地点和活动有没有漏掉。可以「恢复原稿」，也可以自己修改后再发送。实际问题会随模型和草稿变化。

| 选择邀请对象 | 勾选活动并补充语气 | 核对更新后的草稿 |
| --- | --- | --- |
| [![选择邀请对象](clarify-reader.png)](clarify-reader.png) | [![勾选活动并补充语气](clarify-note.png)](clarify-note.png) | [![核对更新后的草稿](clarify-ready.png)](clarify-ready.png) |

## 一起写作

[下载 21 秒演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/write.mp4) · [查看使用说明](https://github.com/ChosenEcho/write-together#readme)

**轮流写一个结尾。** 请 AI「起草《沿河散步》这篇短文，写到孩子在桥下放落叶就好，存成纯文本」。在正文末尾自己加一句「天快黑了，我也该回家了」。

再说「只改最后一段，写出天色渐暗的感觉」。比较两个结尾，试试「撤销 AI 修改」，选中原句，换成自己的版本。按 `Ctrl+S` 保存，再打开文件检查最后一行。

> 我也挑了一片叶子，蹲下来，等他喊开始。

[读一读保存后的短文](riverside.txt)

| 只改最后一段 | 选中原来的结尾 | 保存自己的版本 |
| --- | --- | --- |
| [![只改最后一段](write-edit.png)](write-edit.png) | [![选中原来的结尾](write-select.png)](write-select.png) | [![保存自己的版本](write-save.png)](write-save.png) |

## 一起画画

[下载 21 秒演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/draw.mp4) · [查看使用说明](https://github.com/ChosenEcho/draw-together#readme)

**画一张读书会插图。** 试着说「给《沿河散步》画一张横版插图。夕阳下有青山、秋树和一条小帆船，左上角留给我写标题」。

打开全屏画布，用画笔在天空添三只鸟。拖出文本框，输入「沿河散步」，拖动边框排好位置，再拖动角上的控制点改变文本框大小。完成后另存为 SVG，保留可继续编辑的图形。

[查看保存的矢量插图](riverside.svg)

| 画出河湾和帆船 | 拖动文本框调整大小 | 保存带标题的插图 |
| --- | --- | --- |
| [![画出河湾和帆船](draw-river.png)](draw-river.png) | [![拖动文本框调整大小](draw-size.png)](draw-size.png) | [![保存带标题的插图](draw-save.png)](draw-save.png) |

## 一起阅读

[下载 21 秒演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/read.mp4) · [查看使用说明](https://github.com/ChosenEcho/read-together#readme)

**让大家先读同一句话。** [下载两页共读选文《沿河散步》](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/riverside.pdf)，保存到工作区，用阅读面板打开。翻到第 2 页《水里的桥》，选中下面这句原文。

> 河水把一座桥，慢慢读成了两座。

点「引用」，输入「读书会上，怎么讲这个‘读’字？」。发送前先核对引文和页码，发送后可以对照右侧原文，试试把「读」换成「照」。这份选文和写作示例是同一主题的两份独立作品。

| 选中描写桥影的句子 | 把引文放进输入框 | 对照原文看回答 |
| --- | --- | --- |
| [![选中描写桥影的句子](read-select.png)](read-select.png) | [![把引文放进输入框](read-quote.png)](read-quote.png) | [![对照原文看回答](read-discuss.png)](read-discuss.png) |

## 一起记忆

[下载 21 秒演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/showcase/memory.mp4) · [查看使用说明](https://github.com/ChosenEcho/memory-together#readme)

**把开场方式留给下次。** 告诉 AI「我们每次读书会开场，先请一位伙伴朗读喜欢的句子，大家轮流说说眼前浮现的画面，最后再聊作者的写法。请记住这个习惯」。

打开「设置 → 一起记忆」，搜「读书会」，点开相关主题并核对正文。需要更正时，回到对话告诉 AI 具体哪句变了。也可以暂停长期记忆，重新开启后查看历史快照。暂停会保留已有内容。

| 搜索读书会 | 核对开场安排 | 查看历史快照 |
| --- | --- | --- |
| [![搜索读书会](memory-search.png)](memory-search.png) | [![核对开场安排](memory-note.png)](memory-note.png) | [![查看历史快照](memory-history.png)](memory-history.png) |
