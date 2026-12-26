# 六个插件的发布状态

[系列首页](../README.md) · [发布状态工作流](../.github/workflows/release-status.yml) · [检查脚本](../scripts/check_release_status.py) · [公开索引](https://chosenecho.github.io/dsh-plugin-index/index.json)

## 从公开发行版核对

准备 Python 3.12、Git 和已登录的 GitHub CLI。在总仓根目录执行以下命令。只需本仓，无需安装插件、启动 DSH 或访问用户数据。

```sh
python -X utf8 -B scripts/check_release_status.py
```

每个插件显示最高正式版标签、远端 main 的提交前缀和核对结果。加 `--json` 可取得完整提交、对应 CI 链接、资产 SHA-256 和具体差异。所有条目通过时退出码为 0。发现差异、资料不全或网络故障时返回非零。检查只读，不创建发行版，也不修改或修复索引。

- 核对六个正式包与唯一仓库的对应关系。按数值选择已公开的最高正式版，忽略预发布、草稿和不规范的标签。
- 核对默认 Pages 地址和索引 main。逐包核对来源、标签提交、包名、版本和 DSH 兼容范围。
- 检查标签提交和当前 main 各自的 push CI、实际执行的 L0–L2 步骤、回归命令和基线。相同提交只查一次。发布后只有文档、测试或独立索引变动时，保留两个提交的证据，不要求再发一版。
- 从公开地址下载发行包，核对 GitHub 资产摘要、校验文件、安装入口和插件自身文件与标签的内容。允许文本换行差异。依赖目录随整包摘要核对，不与源码树逐文件比较。全程不解包到磁盘、不运行下载代码。

## 同时检查本机

在具有完整工作区的机器上指定工作区文件。路径以实际位置为准。

```sh
python -X utf8 -B scripts/check_release_status.py --workspace ../TryTogether.code-workspace
```

本机模式额外检查六个插件、系列总仓和索引仓的 Git 状态。根据 origin 定位仓库，忽略在研目录。未提交文件、本地 HEAD 与远端不一致、包清单版本落后或超前都会列出。

已有的 `.regression/report.json` 会与包身份、版本、用例清单和基线差异核对。缺少本机报告时 JSON 标为 `absent`。历史报告没有提交标识时 `commit` 为 `null`，不能证明是该提交的回归结果。正式验收以精确对应提交且实际执行回归的远端 CI 为据。工作树有变动时应在目标插件仓重新验证。

## 如何处理异常

1. 本机有改动时先复核范围。检查功能改动是否已更新版本及变更说明，验证通过后再提交。
2. 远端 main 与正式版存在产品差异时，确认是否仍在开发。需发布时从已通过 CI 的同一提交创建标签和草稿，上传安装包与 `SHA256SUMS.txt`，核对后公开。
3. 索引滞后时查看[自动同步](https://github.com/ChosenEcho/dsh-plugin-index/actions/workflows/sync.yml)与 Pages 部署。待默认地址更新后复验，不要手工把旧标签改指新提交。
4. 归档内容与标签不一致时，先核对构建和打包来源。避免覆盖已公开的历史版本。

远端检查每日 UTC 02:26 调度，也可从 Actions 手动启动。它只检查公开状态。总仓 push 和 PR 的离线测试覆盖判断规则，所有插件继续独立构建、测试和发布。
