# LRY Agent

一套个人插件，供 **Codex、Cursor 和 Antigravity** 共用。推荐为当前系统用户全局安装一次。任何项目都能调用，日常对话默认不启用。

## 使用

在输入框里选择 `lry-mode`，把任务写在同一条消息中。

| 工具 | 示例 |
| --- | --- |
| Codex | `$lry-mode 帮我梳理这个仓库的启动流程` |
| Cursor | `/lry-mode 帮我梳理这个仓库的启动流程` |
| Antigravity | `/lry-mode 帮我梳理这个仓库的启动流程` |

Codex 的部分版本会给技能名加上插件前缀。输入 `$` 搜索 `lry-mode`，如果菜单显示 `lry-agent:lry-mode`，选用完整名称即可。

**只对本次请求生效。** 单独调用入口可以检查安装。询问命令用法、在代码块里提到命令或发送普通消息，都不启用模式。客户端可索引入口名称与简介。工作偏好和流程只有显式调用后才读取。插件不注册常驻规则、启动钩子或后台服务。

## 主代理如何分工和验收

**主代理负责最终结果。** 它先确定验收条件、拆解任务，再把具体执行交给子代理。独立任务可以并行。同一处改动即使只适合一人实现，也由一名子代理负责，主代理准备验收样例。

例如，在技能菜单选中 `lry-mode` 后发送这条请求。

> 导出 CSV 时，备注里有英文逗号就会串列。请修复并补一个回归测试。

在支持委派的会话中，工具记录应能看到主代理启动子代理、收回修改、亲自查看代码和测试差异，再用含逗号的备注生成并读回 CSV。主代理根据实际列数和字段值写出自己的结论，说明尚未验证的部分。

简单问答或改错字可直接完成。用户要求单独处理、客户端不支持委派或启动失败时，主代理说明限制，自行执行和验证。

## 推荐安装方式

在 macOS 或 Linux 上，将仓库克隆到长期保留的位置。已经克隆时，进入仓库根目录执行后两条命令即可。需要 Python 3.9 或更高版本，无第三方依赖。

```sh
git clone https://github.com/littleshy13423/lry-agent.git
cd lry-agent
python3 scripts/install.py --dry-run
python3 scripts/install.py
```

脚本为当前用户创建两个软链接。Codex 和 Antigravity 共用 `~/.agents/skills/lry-mode`，Cursor 使用 `~/.cursor/skills/lry-mode`。它们都指向 [skills/lry-mode](skills/lry-mode/)。已有同名内容时停止，不覆盖。无需管理员权限，不修改任何业务项目。

安装后新建会话，从技能菜单选择入口。更新时在仓库执行 `git pull --ff-only`。移动或删除仓库前运行以下命令，仅移除指向该仓库的链接。

```sh
python3 scripts/install.py --remove
```

## 通过插件管理器安装

偏好使用客户端插件管理器时，可按需选择下表中的安装方式。每个客户端选一种安装方式即可，避免出现重复入口。

| 客户端 | 用户级安装 |
| --- | --- |
| Codex | 运行 `codex plugin marketplace add littleshy13423/lry-agent`，再运行 `codex plugin add lry-agent@lry-plugins` |
| Cursor | 从支持自定义插件的管理界面导入本仓库。清单见 [.cursor-plugin/plugin.json](.cursor-plugin/plugin.json)。也可使用上面的全局安装脚本 |
| Antigravity | 使用 `agy plugin install https://github.com/littleshy13423/lry-agent`，见[官方插件文档](https://antigravity.google/docs/plugins) |

## 扩展这个框架

当前版本为 `0.2.0`。三个客户端共用一个入口。

- [SKILL.md](skills/lry-mode/SKILL.md) 负责显式激活。Cursor 和 Antigravity 使用 `disable-model-invocation: true`，Codex 通过 [agents/openai.yaml](skills/lry-mode/agents/openai.yaml) 关闭隐式调用。
- [references/mode.md](skills/lry-mode/references/mode.md) 记录激活后的偏好。新增工作流时，将文档放在同一目录，在模式配置里写明何时读取。保持单一入口，避免独立技能绕过激活条件。
- [委派与验收](skills/lry-mode/references/delegation.md) 定义主代理的职责。[执行者约定](skills/lry-mode/references/worker.md) 限定子代理的任务范围和交付证据。
- 运行 `python3 scripts/check.py` 检查三端清单、版本、入口和显式调用设置。发布新版本时同步更新三份插件清单。

本仓库公开。请把私密信息、密钥和个人对话记录留在仓库之外。
