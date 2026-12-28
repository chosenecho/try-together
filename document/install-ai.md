# 给 AI 的安装指引

国内优先用 `git+https://gitee.com/chosenecho/try-together.git`。用 Git 匿名浅克隆 `https://gitee.com/chosenecho/try-together.git` 到新临时目录，只读根目录的 `index.json`。GitHub 源为 `https://raw.githubusercontent.com/ChosenEcho/try-together/main/index.json`。两个源任选其一，已有配置优先沿用，勿重复添加。

1. 确认现有 DSH 配置（如 `desktop` 或 `web`）。等用户保存并退出 DSH，备份 `$DSH_HOME/profiles/<profile>/` 下的配置和锁文件。`DSH_HOME` 默认为 `~/.dsh`。

2. **先加源，即使插件已安装。** 在该目录中只补缺项，保留其他源和设置。

   - `package.json` 的 `dsh.profile.bundles` 加入 `@deepseek-ai/dsh-experimental-plugin-market-bundle`。
   - `cordis.patch.yml` 找到或新建 `id: plugin-market`、`name: "@deepseek-ai/dsh-plugin-market"` 的条目，将上方网址追加到 `config.indexes`。

3. **安装指定插件。** 已安装则跳到第 4 步。在索引 `plugins` 中按名称或包名唯一匹配，取 `versions[0]`。确认 `engines.dsh` 与 `dsh --version` 一致，`source.url` 和 `repository.url` 相同，且与所选源及系列目录中的对应仓库匹配（国内用 `https://gitee.com/chosenecho/<repo>`，GitHub 用 `https://github.com/ChosenEcho/<repo>`），`source.commit` 为 40 位十六进制。一起听写仅支持 Windows x64 Desktop。核对无误后执行以下命令。

   ```sh
   dsh plugin --profile "<profile>" add "git+<source.url>.git#<source.commit>"
   ```

4. 回读配置，确认索引已启用、源地址只出现一次，核对插件版本、来源提交和启用状态。分别报告加源和安装结果，遇到错误就停止并说明原因。
