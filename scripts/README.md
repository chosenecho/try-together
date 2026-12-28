# 总仓脚本

[文档目录](../document/README.md) · [总仓自检](../document/README.md#总仓自检) · [发布流程](../document/release-status.md)

下表命令从总仓根目录运行。插件回归由对应插件仓独立执行。

| 任务 | 入口 | 影响 |
| --- | --- | --- |
| 核对正式包、图标、CI 和索引 | [check_release_status.py](check_release_status.py) | 只读访问公开发行版，需 GitHub CLI 和 Pillow。 |
| 比较公开版本与本地索引 | [index/sync.py](index/sync.py) | 加 `--check` 只读。省略时会更新索引文件。 |
| 核对索引结构 | [index/validate.mjs](index/validate.mjs) | 使用 DSH 的索引解析器读取本地文件。包名与仓库的对应表见 [registry.json](index/registry.json)。 |
| 构建演示素材 | [build_media_kit.py](build_media_kit.py) | 按[离线素材说明](../document/README.md#制作离线素材包)写入新的压缩包。 |

## 复查历史实验

`series_*`、`explore-*`、`writing_*` 和 `pdf_http_probe.py` 保留当时的目录与环境假设。部分脚本会修改本机部署、启动浏览器或发起真实模型请求。复查前先确认脚本使用的工作区、配置及目标。连接和排障见 [dsh_lab](dsh_lab/README.md)。
