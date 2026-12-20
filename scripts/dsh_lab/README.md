# 连接算力机上的 DeepSeek Harness

[返回项目](../../README.md)

## 连接与退出

启动本机 Magpie 网关，双击 [open.cmd](open.cmd) 或从仓库根目录运行 [open.py](open.py)。浏览器打开后保留终端，选择 `work` 和需要的官方预设。Ctrl+C 断开隧道，远端服务和作品会保留。

从仓库根目录运行异地入口需要预先配置 `pc-gpu-away`。异地链路尚未复验。

~~~powershell
python -B scripts/dsh_lab/open.py --away
~~~

[连接脚本](open.py) 将本机回环端口转发到远端 Web，并把远端模型连接转回本机 Magpie 网关。断开后模型通道也会关闭。

## 排障

| 现象 | 检查 |
| --- | --- |
| 无法启动 | 确认游戏优先检查已通过，SSH 别名可用，所需端口没有被其他隧道占用 |
| 页面能开但模型无响应 | 确认连接终端仍开着，Magpie 网关和 DeepSeek 路由可用 |
| 技能只作为文字发送 | 新开标准会话，输入命令前缀，从候选中选中技能 |
| 插件缺失 | 登录后核对 Web 配置、实际加载的包和版本兼容性 |

只读检查服务状态：

~~~powershell
ssh pc-gpu "wsl.exe -u root -- systemctl is-active ka-dsh.service"
~~~

服务按需启动。确认没有人在使用后，才可用同一命令将 `is-active` 换成 `stop` 停止服务。日志包含登录链接，禁止转发。环境与 WSL 共享内核和网络，其他能连接远端回环端口的进程也可能访问网关。仅在可信算力机使用。模型和搜索请求按实际服务计费。
