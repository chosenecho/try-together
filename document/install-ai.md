# 给 AI 的安装指引

**国内优先用 Gitee，GitHub 备用。** 用户指定源时按其要求安装。

1. **读索引**
   - Gitee 源为 `git+https://gitee.com/chosenecho/try-together.git`。执行 `git clone --depth 1 https://gitee.com/chosenecho/try-together.git <临时目录>`，读取根目录的 `index.json`。
   - GitHub 源为 `https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json`，直接读取。
2. **加源**　等用户保存并退出 DSH 后，备份 `$DSH_HOME/profiles/<profile>/` 的配置和锁文件，默认根目录为 `~/.dsh`。保留原配置，只补缺项。
   - `package.json` 的 `dsh.profile.bundles` 加入 `@deepseek-ai/dsh-experimental-plugin-market-bundle`。
   - `cordis.patch.yml` 中 `id: plugin-market`、`name: "@deepseek-ai/dsh-plugin-market"` 的 `config.indexes` 加入所选源地址。
3. **安装**　按插件名或包名唯一匹配。市场名称末尾的「（测试中）」是状态标记，匹配中文名时可去掉这个后缀。保留原包名，取 `versions[0]`。核对 `engines.dsh` 与 `dsh --version` 一致，`source.url` 和 `repository.url` 均指向同一源下的 [chosenecho 仓库](../README.md#插件与仓库)，`source.commit` 为 40 位十六进制。已安装则跳过。一起听写限 Windows x64 Desktop。

```sh
dsh plugin --profile "<profile>" add "git+<source.url>.git#<source.commit>"
```

替换占位符后执行。出错即停。核对并报告索引地址、插件版本、来源提交和启用状态。
