# 六个插件的发布状态

[系列首页](../README.md) · [发布状态工作流](../.github/workflows/release-status.yml) · [检查脚本](../scripts/check_release_status.py) · [公开索引](https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json)

总仓每半小时从六个插件的正式 Release 同步 [index.json](../index.json)，也可手动运行 [Sync plugin index](../.github/workflows/sync.yml)。本地只读核对用 `python -B scripts/index/sync.py --check`。

## 国内镜像

国内源是 `git+https://gitee.com/chosenecho/try-together.git`。DSH 从默认分支读取根目录的 `index.json`。不要使用会重定向的 Raw 地址。国内索引内嵌图标，保持正式版本、包名、DSH 要求和提交不变，下载指向 Gitee。

同一工作流每半小时和手动触发时都会核对国内镜像，即使 GitHub 索引没有变化也会重试。先同步六个插件的 main 和正式版本标签，匿名核对全部提交后再更新总仓。同步不强推、不删除分支或覆盖已有标签。若失败，先查 Actions 日志和冲突的引用，修复后重新运行 Sync plugin index。不要在 Gitee 上强制从 GitHub 导入总仓，否则国内索引将被海外版覆盖。

专用公钥在 Gitee 个人设置中，私钥只交给 GitHub 总仓 Actions 的 `GITEE_MIRROR_SSH_KEY`。这是账号级 Git 权限。轮换时先添加新公钥并替换密钥，手动运行验证后撤销旧公钥。主机密钥变化时先独立核实，再更新固定值。

## 准备候选包

1. 逐仓比较上个正式标签、当前提交与工作树。若只有文档或测试变化，可保留现有正式版本。产品修复按本仓版本策略更新 `package.json`、对应的锁文件、安装说明和 `CHANGELOG.md`。保留旧版发布记录。
2. 在目标仓执行 `npm run regression`，核对本次版本、运行环境、跳过项和基线。使用 `npm pack --ignore-scripts --json` 生成候选包，将输出放到独立目录。检查安装入口、资源、包清单和 SHA-256。不要把本机报告、缓存、调试日志或其他仓的改动混进提交。
3. 按仓列出拟提交文件，独立审查产品边界和验证结果。准备阶段保留本地候选与发布说明草稿。远端标签、正式 Release 和安装索引仍指向已发布版本。

## 正式发布与安装来源

获准发布后，核对目标提交的主分支 CI。使用同一提交的 `vX.Y.Z` 标签和 Release 草稿，上传 `包名-X.Y.Z.tgz` 与 `SHA256SUMS.txt`。校验文件每行写 SHA-256 和对应文件名。核实标签、包名、版本、内容和摘要后再公开。若候选内容改变，重新构建和验证。

[索引同步](../scripts/index/sync.py)读取已公开的正式发行版。插件独立发布，无需更新历史系列标签。索引同步后，再按下节检查用户实际获得的版本。

## 从公开发行版核对

准备 Python 3.12、Git 和已登录的 GitHub CLI。运行 `python -m pip install Pillow` 安装 PNG 解码依赖。在总仓根目录执行以下命令。只需本仓，无需安装插件、启动 DSH 或访问用户数据。

```sh
python -X utf8 -B scripts/check_release_status.py
```

检查六个插件仓库首页的 AI 安装入口。每个插件显示最高正式版标签、远端 main 的提交前缀和核对结果。加 `--json` 可取得完整提交、对应 CI 链接、资产 SHA-256 和具体差异。所有条目通过时退出码为 0。发现差异、资料不全或网络故障时返回非零。检查只读，不创建发行版，也不修改或修复索引。

- 核对六个正式包与唯一仓库的对应关系。按数值选择已公开的最高正式版，忽略预发布、草稿和不规范的标签。
- 核对公开安装索引和总仓 main 中的 `index.json`。逐包核对来源、标签提交、包名、版本和 DSH 兼容范围。
- 检查标签提交和当前 main 各自的 push CI、实际执行的 L0–L2 步骤、回归命令和基线。相同提交只查一次。发布后只有文档、测试或安装索引变动时，保留两个提交的证据，不要求再发一版。
- 从公开地址下载发行包，核对 GitHub 资产摘要、校验文件、安装入口和插件自身文件与标签的内容。允许文本换行差异。依赖目录随整包摘要核对，不与源码树逐文件比较。全程不解包到磁盘、不运行下载代码。
- 对照[图标规范](interface-guidelines.md#产品图标与操作图标)检查默认安装源。记忆、阅读、写作、画画直接下载各仓的 PNG，解码检查 360 × 360、透明四角和可见内容。说清、听写解码内嵌 SVG，检查 48 单位画布。逐个核对图标声明、实际资源与发行包内文件的字节，JSON 中的 `iconSha256` 可与浏览器下载记录对照。
- 若提示图标不同，先核对发行包、索引和默认 URL。PNG 跟随 main，发布间隙和缓存尚未刷新时可能短暂不一致。SVG 由安装索引从正式包中提取。更新图标后仍需人工检查深浅主题与小尺寸辨识度。

## 同时检查本机

在具有完整工作区的机器上指定工作区文件。路径以实际位置为准。

```sh
python -X utf8 -B scripts/check_release_status.py --workspace ../TryTogether.code-workspace
```

本机模式额外检查六个插件和系列总仓的 Git 状态。根据 origin 定位仓库，忽略在研目录。未提交文件、本地 HEAD 与远端不一致、包清单版本落后或超前都会列出。

已有的 `.regression/report.json` 会与包身份、版本、用例清单和基线差异核对。缺少本机报告时 JSON 标为 `absent`。历史报告没有提交标识时 `commit` 为 `null`，不能证明是该提交的回归结果。正式验收以精确对应提交且实际执行回归的远端 CI 为据。工作树有变动时应在目标插件仓重新验证。

## 如何处理异常

1. 本机有改动时先复核范围。检查功能改动是否已更新版本及变更说明，验证通过后再提交。
2. 远端 main 与正式版存在产品差异时，确认是否仍在开发。需发布时从已通过 CI 的同一提交创建标签和草稿，上传安装包与 `SHA256SUMS.txt`，核对后公开。
3. 索引滞后时查看[自动同步](https://github.com/ChosenEcho/try-together/actions/workflows/sync.yml)。待默认地址更新后复验，不要手工把旧标签改指新提交。
4. 归档内容与标签不一致时，先核对构建和打包来源。避免覆盖已公开的历史版本。

远端检查每日 UTC 02:26 调度，也可从 Actions 手动启动。它只检查公开状态。总仓 push 和 PR 的离线测试覆盖判断规则，所有插件继续独立构建、测试和发布。
