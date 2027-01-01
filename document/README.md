# 一起试试 · 文档与目录导航

[系列首页](../README.md) · [维护约定](../AGENTS.md)

## 想试一个插件

从[插件和安装方法](../README.md#安装)开始。手边没有素材，可以直接用[短文](showcase/riverside.txt)、[共读 PDF](showcase/riverside.pdf) 或[河边插图](showcase/riverside.svg)。

[实机演示与示例文件](showcase/README.md) · [让 AI 安装](install-ai.md) · [数据与隐私](privacy.md) · [常见问题与反馈](faq.md)

[发布记录](releases/README.md) · [分享文案与演示素材](share.md) · [反馈与维护](feedback.md)

## 想了解产品方向

| 想知道什么 | 从这里读 |
| --- | --- |
| 为什么做这个系列，哪些判断留给模型 | [为什么叫「一起试试」](product-vision.md) |
| 现在有哪些承诺，哪些事情由用户决定 | [系列产品需求](product-requirements.md) |
| 一个兴趣方向是否值得单独做插件 | [候选产品与验证顺序](candidate-products.md) |
| 如何只收藏，或接着查证材料 | [考察与收藏评审](candidates/investigate/review.md) |
| 临时互动作品能否安全运行和重开 | [试验场评审](candidates/playground/review.md) |
| 十个方向分别要做什么，技术上还缺什么 | [十个方向的评审结论与验证条件](candidates/decisions.md) |
| 手改以后 AI 能否接续，离开以后能否带走作品 | [真实模型、宿主和十个原型的验证边界](candidates/verification.md) |
| 新设想落到一次使用中是什么样 | [从兴趣出发的十个方向](candidates/interests.md) |
| 哪些场景今天就可以试 | [离线体验版](studio/README.md) |

产品理念说明取舍。候选方案和审查记录用于讨论。判断实际功能时，先查系列需求，再查对应插件仓的 `docs/PRD.md`。

## 要改什么

开发从目标仓的 `docs/README.md` 进入，先对照 PRD、架构和用户授权。维护现行说明时看[评审边界](development-guidelines.md#人工评审)，涉及宿主时另看[版本适配](development-guidelines.md#deepseek-harness-版本)。

| 问题 | 在哪里维护 |
| --- | --- |
| 哪些插件已正式加入，委托和接手有哪些边界 | [系列产品需求](product-requirements.md)定义正式成员与共同职责。[十三个正式插件](../README.md#开始使用)可分别查看源码。 |
| 插件如何独立开发、验证、发布 | [开发规范](development-guidelines.md)规定工程范围。具体命令、候选包和回归基线归各插件仓。 |
| 产品图标、交互、文案、语言和无障碍怎么处理 | [界面规范](interface-guidelines.md)定义共同原则。具体操作、状态和失败反馈归插件的界面文档。 |
| 已有项目怎样并入系列 | [接入已有插件](onboarding.md)说明身份核对、文档映射、测试缺口和改名影响。只有设想时先查[候选方向](candidate-products.md)。 |
| 多个项目出现同类故障 | [错误记录](error-log.md)保留复现条件和不同版本的结果。能复现的最小测试回到受影响的各仓。 |
| 哪个版本可安装 | 查[安装索引](../index.json)中对应包的版本、`engines.dsh` 和来源提交。[发布状态检查](release-status.md)可核对发行包、CI、索引和本地工作树。 |

## 资料放在哪里

- 本目录保存现行系列说明。用户入口、演示和素材分别由[首页](../README.md)、[示例目录](showcase/README.md)和 [media/](media/) 维护。
- 插件的具体行为、覆盖清单和版本变更放在插件仓。准备发布时先看[候选包检查](release-status.md#准备候选包)。系列历史说明保留当时版本和链接。
- [候选方向](candidate-products.md)与正式需求分开维护。实验记录、临时安装环境和本机验收报告留在各自工作区，不进入发行包。

## 制作离线素材包

在总仓根目录运行 `python -B scripts/build_media_kit.py media.zip`，目标文件须不存在。解压后打开 `index.html`，检查七段视频、原图、示例和分享文案。首次发布的素材请从对应标签构建，更新演示时同步维护[素材清单](../scripts/build_media_kit.py)与[离线页面模板](media/gallery.html)。

## 总仓自检

在仓库根目录使用 Python 3.12，按[工作流](../.github/workflows/test.yml)准备依赖。

```sh
python -m pip install pytest httpx pyyaml Pillow
python -B -m pytest -q tests -p no:cacheprovider
python -B -m unittest discover -s scripts/index
```

以上命令验证本仓导航、十三个正式成员与仓库、包名的对应关系及准备清单是否重复、图标与发行包校验的离线用例、场景读取和模型中继的本地逻辑。无需相邻仓库、宿主、凭据或在线模型。插件行为在各自仓库验收。

## 保留的工具与资料

| 位置 | 用途与限制 |
| --- | --- |
| [plugins/](../plugins/) | [dsh-make 技能](../plugins/dsh-make/skills/make-an-idea/SKILL.md)和 [dsh-map 原型](../plugins/dsh-map/)保留在原路径。正式成员和可安装版本分别查上表。 |
| [testkit/](../testkit/) | 旧联合执行器按[配置](../testkit/env.toml)从相邻目录找源码，仍含旧探索项目。直接执行 `testkit/tt.py test` 默认包含 L3，可能启动宿主。 |
| [tests/](../tests/) | 保留[联合场景](../tests/scenarios/)和[早期样本](../tests/fixtures/)。当前自检会读取场景，删除或迁移前核对测试引用。 |
| [脚本目录](../scripts/README.md) | 从这里区分现行发布工具、素材工具和历史实验。旧部署与模型探针仅在复查对应实验时使用。 |
| `results/` | 本仓忽略的本机运行结果。分享证据前去除凭据、个人路径、真实对话、录音和作品。 |
