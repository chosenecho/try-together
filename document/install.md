# 安装、升级与卸载

[系列首页](../README.md) · [数据与隐私](privacy.md) · [常见问题](faq.md) · [反馈问题](https://github.com/ChosenEcho/try-together/issues/new/choose)

[首次安装](#首次安装) · [更新与迁移](#更新与迁移) · [停用与卸载](#停用与卸载) · [回退到旧版](#回退到旧版) · [Web 命令行](#web-命令行)

## 首次安装

六个插件可以分别安装。建议先选一个，在不含私人资料的工作区里试用。第三方插件会在你的权限下运行，添加前请核对来源。

- **版本**　当前六个正式包仅支持 DeepSeek Harness（DSH）`0.4.0-rc.1`。核对插件详情中的宿主要求和本机完整版本号，包括 `rc` 后的数字。自行部署 Web 时使用 Node.js 24 或更高版本。
- **一起听写**　只支持 Windows x64 Desktop。准备约 615 MB 的语音模型下载，下载和校验完成后再次启动才会开麦。使用远程会话模型时，请先看[文字整理会发送什么](privacy.md#一起听写)。
- **一起画画**　在运行 DSH 的机器上需要可用的 Chrome、Edge 或 Chromium 来生成画布预览。

### 添加系列索引

下面以「一起写作」为例。截图和视频录自 Windows 上的 DSH Desktop `0.3.0-rc.4`，仅示意操作位置。[45 秒实机分步演示](https://raw.githubusercontent.com/ChosenEcho/try-together/main/document/installation/install.mp4) · [打开安装页](https://chosenecho.github.io/try-together-index/) · [让本机 AI 用命令行安装](install-ai.md)

**1. 开启「发现」**

点左侧「插件」，向下找到「实验性插件」，打开「自定义插件索引」。顶部已有「发现」时跳过这一步。

![侧栏的插件入口和自定义插件索引开关](installation/enable.png)

**2. 添加一起试试**

点顶部「发现 → 添加索引源」。已有其他来源时，从来源菜单进入「管理索引源」。

![发现页的添加索引源按钮](installation/discover.png)

把下面的安装源地址完整复制到「源地址」，点「添加」。如果已添加过，选择已有的一起试试索引并刷新。

```text
https://chosenecho.github.io/try-together-index/index.json
```

![在源地址中粘贴一起试试索引](installation/source.png)

**3. 安装一个插件**

添加后关闭弹窗，确认当前来源是「一起试试」。此时只是载入了清单。找到「一起写作」，点右边的「安装」。

![一起试试的六个插件与各自的安装按钮](installation/list.png)

核对作者、仓库和提交。一起写作的来源应为 `ChosenEcho/write-together`，确认信任再点「安装」。

![一起写作安装确认框](installation/confirm.png)

**4. 立即启用**

点击「立即启用」。如果关掉了弹窗，到「插件 → 已安装」打开相应开关。若宿主要求重启或暂时看不到入口，保存工作后完整退出并重新打开同一配置。Web 用户按需重启对应的服务并刷新页面。

![装好后点击立即启用](installation/finish.png)

**5. 写下第一句话**

回到会话，打开右侧边栏，从「开始」选择「写作」。已有其他标签时，先点「新标签页」。

![右侧边栏里的写作入口](installation/tools.png)

点「新建文稿」并输入一句话。出现「草稿已暂存」说明编辑器可用。要把作品保存到工作区，请点「命名并保存」。

![输入沿河散步后草稿已暂存](installation/draft.png)

### 如何知道装好了

| 插件 | 应看到的包名 | 第一次检查 |
| --- | --- | --- |
| [一起记忆](https://github.com/ChosenEcho/memory-together#readme) | `dsh-memory-together` | 打开「设置 → 一起记忆」，确认能查看主题和长期记忆开关。 |
| [一起阅读](https://github.com/ChosenEcho/read-together#readme) | `dsh-reading-together` | 把有文字层的 PDF 放入工作区，打开阅读面板，试着选中一行。 |
| [一起写作](https://github.com/ChosenEcho/write-together#readme) | `dsh-writing-together` | 打开写作面板，新建草稿并输入一句话。 |
| [一起画画](https://github.com/ChosenEcho/draw-together#readme) | `dsh-drawing-together` | 打开画布，画一条线，再撤销。 |
| [一起说清](https://github.com/ChosenEcho/dsh-clarify#readme) | `dsh-clarify-together` | 在输入框里写一句请求，找「澄清」按钮。 |
| [一起听写](https://github.com/ChosenEcho/dsh-local-dictation#readme) | `dsh-voice-input-together` | 在对话输入框旁找麦克风，首次启动时核对模型和授权说明。 |

## 更新与迁移

**先看已安装的包名。** 和上表相同就按同名更新处理。若是下表中的旧名，请先备份再换包。索引更新不会替你移除旧包。

### 先保存和备份

等写入完成，停止录音或下载。给未命名的稿件取名，保存文稿与画布，复制未发送的输入框文字。退出 DSH 后，备份当前配置和工作区。不要把备份放在即将被卸载的插件目录内。

| 原来用的插件 | 换包前还要保留什么 |
| --- | --- |
| 一起写作 `dsh-writing` | 工作区里的 `.md` 和 `.txt`。先处理冲突和待恢复稿件，单独保存仍要保留的版本。 |
| 一起阅读 `dsh-reading` | PDF 和工作区内的 `.dsh-reading-bookmarks.json`。旧版批注和进度不会自动变为新版书签。 |
| 一起画画 `dsh-drawing` | 原工作区的 `drawings/` 和其他保存位置的 SVG。早于 0.4.0 的内部草稿和撤销历史不会迁移。 |
| 一起说清 `dsh-clarify` | 把重要的原稿和修改结果分别复制出来。检查是否另有旧名的本地副本。 |
| 一起听写 `dsh-local-dictation` | **先备份模型**。把插件目录下的 `models/X-ASR-zh-en/160ms` 连同 `.part` 文件复制到独立位置。已有独立缓存时保留原设置。[模型复用方法](https://github.com/ChosenEcho/dsh-local-dictation#备份模型) |

**一起记忆另有数据目录。** 连同快照一起备份整个 `$DSH_HOME/memory-together/`，默认在 `~/.dsh/memory-together/`。旧 Explore（`dsh-explore-together`）有独立数据。请先停用它，保留旧目录，新插件不会自动读取、迁移或删除这些资料。

### 同名更新

在「发现」中刷新系列索引。若显示「有新版本」，核对版本后点「更新」。若当前安装来源只允许重新安装，按下面的卸载步骤移除原包，再从系列索引安装同名新版。听写的模型可能放在包内，同名更新前也要备份。

### 旧包更名

1. 先确认「发现」里能找到兼容的新包，备份已完成。
2. 在「已安装」里停用并卸载对应旧包，按提示重启。不要同时启用同一插件的新旧包。
3. 在同一配置安装并启用新包，恢复原先需要的设置，再完整重启。按上表检查入口，核对文稿、书签、画布、记忆或模型。发现数据异常时先停止写入，保留备份和现状。

## 停用与卸载

- **暂时不用**　在「插件 → 已安装」中关闭相应插件。若只想暂停长期记忆，可在「设置 → 一起记忆」中关闭「长期记忆」，仍能查看现有内容。
- **移除插件**　完成[备份](#先保存和备份)，在「已安装」里打开插件，停用后点「卸载」，核对名称并确认。完整重启后确认入口消失，原有作品仍可找到。
- **移除索引**　在「发现 → 管理索引源」中移除来源。它只移除发现入口，已装插件仍需单独卸载。
- **处理数据**　卸载不能替代删除作品、历史快照、缓存和会话记录。如果准备永久清空记忆，需要在卸载前通过设置页操作。[逐项查看数据去向](privacy.md#停用后还会留下什么)

## 回退到旧版

先将升级后的新作品另存一份。打开上表相应仓库的 Releases，确认目标版本、包名和 DSH 兼容范围。系列索引只展示最新正式版。停用并移除当前包，使用旧版本对应的标签或发行包安装，按需从备份恢复旧配置。保留原始备份，先用副本验证能否打开新版编辑过的文件。

## Web 命令行

只在运行 DSH 的机器上操作。先核对配置名称和是否已经安装。通过界面安装过的用户无需重复执行。

以 `web` 配置安装一起阅读为例。在[正式索引](https://chosenecho.github.io/try-together-index/index.json)找到 `dsh-reading-together`，确认 `versions[0].engines.dsh` 与 `dsh --version` 一致。把下方的 `<source.commit>` 替换为该版本 `source.commit` 的完整提交号。

```sh
dsh plugin --profile web add "github:ChosenEcho/read-together#<source.commit>"
```

只有在已经备份、决定卸载时才执行下面的命令。若提示必须停止配置，先关闭对应的服务。

```sh
dsh plugin --profile web remove dsh-reading-together
```

安装或移除后重新启动相同配置。[找不到入口或安装失败](faq.md#看不到发现)
