# 给 AI 的安装指引

1. 确认插件和现有 DSH 配置（如 `desktop`、`web`）。已安装就报告现状，不覆盖。
2. 在[安装索引](https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json)的 `plugins` 中按中英文名称或包名匹配唯一一项，取 `versions[0]`。确认 `engines.dsh` 与 `dsh --version` 一致，`source.url` 与 `repository.url` 相同且属于 `https://github.com/ChosenEcho/`，`source.commit` 为 40 位十六进制提交号。一起听写仅支持 Windows x64 Desktop。
3. 等用户保存并退出 DSH，备份配置和锁文件。填入配置名、仓库名和提交号后执行。

```sh
dsh plugin --profile "<profile>" add "github:ChosenEcho/<repo>#<source.commit>"
```

4. 核对包名、版本、锁文件中的提交号和启用状态，告诉用户结果。遇到不匹配或失败就停止并说明原因。
