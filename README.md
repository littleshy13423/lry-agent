# LRY Agent

一套个人插件，供 **Codex、Cursor 和 Antigravity** 共用。推荐为当前系统用户全局安装一次。任何项目都能调用，日常对话默认不启用。

## 使用

在输入框的 Skill 菜单中选择 `lry-mode`，把任务写在同一条消息中。

| 工具 | 示例 |
| --- | --- |
| Codex | `$lry-mode 帮我梳理这个仓库的启动流程` |
| Cursor | `/lry-mode 帮我梳理这个仓库的启动流程` |
| Antigravity | `/lry-mode 帮我梳理这个仓库的启动流程` |

部分 Codex 版本会给 Skill 名称加上插件前缀。输入 `$` 搜索 `lry-mode`，如果菜单显示 `lry-agent:lry-mode`，选用完整名称即可。

**手动调用。** 客户端通过配置关闭自动调用。插件不写入常驻规则，也不保存启用状态。同一会话中，已加载的内容仍可能影响后续回答。

## 分工与验收

主 Agent 先确定交付物和完成条件。调研只读，发布需要授权。

代码任务先从需求出发，确定核心数据结构和状态归属，再选择最小完整改动。比如多处都要判断订单能否取消，先看能否共用同一条业务规则。审查时，维护者应当能从调用处追到判断依据，知道哪些操作会改变结果。

小事、用户要求单独完成或无法委派的任务由主 Agent 自行处理。其余任务交给 Subagent，独立任务并行，同一处写入由一人负责。

每份任务简报写清目标、分工、读写范围、适用规则、验收方法和交付物，并附上可访问的资料路径，让 Subagent 无需翻阅此前对话就能开工。

Subagent 只处理约定的任务，不转派、不追加验收条件。分析大量代码或日志后，交回关键结论和证据位置。遇到阻碍时向主 Agent 说明，不直接打断用户。

主 Agent 亲自核对改动或原始来源，根据证据解决分歧，判断是否需要询问用户。多次尝试都失败时，先检查共同假设。达到目标后停止，由主 Agent 统一撰写结论并注明未确认的部分。

## 推荐安装方式

在 macOS 或 Linux 上，将仓库克隆到长期保留的位置。已经克隆时，进入仓库根目录执行后两条命令即可。需要 Python 3.9 或更高版本，无第三方依赖。

```sh
git clone https://github.com/littleshy13423/lry-agent.git
cd lry-agent
python3 scripts/install.py --dry-run
python3 scripts/install.py
```

脚本为当前用户创建两个软链接。Codex 和 Antigravity 共用 `~/.agents/skills/lry-mode`，Cursor 使用 `~/.cursor/skills/lry-mode`。它们都指向 [skills/lry-mode](skills/lry-mode/)。已有同名内容时停止，不覆盖。无需管理员权限，不修改任何业务项目。

安装后新建会话，从 Skill 菜单选择入口。更新时在仓库执行 `git pull --ff-only`。移动或删除仓库前运行以下命令，仅移除指向该仓库的链接。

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

## 维护

入口 [SKILL.md](skills/lry-mode/SKILL.md) 定义主 Agent 的职责和工程原则。[playbooks/](skills/lry-mode/playbooks/) 按任务类型按需加载单个流程文件。[Subagent 守则](skills/lry-mode/worker.md) 说明执行边界和交付要求。

Cursor 和 Antigravity 插件通过 `SKILL.md` 文件头的 `disable-model-invocation: true` 关闭自动调用。Codex 使用 [agents/openai.yaml](skills/lry-mode/agents/openai.yaml) 中的 `policy.allow_implicit_invocation: false`。

**整个 `skills/lry-mode/` 目录共用一份预算。** 总字节数和静态 token 总量分别不超过 [poteto-mode 固定版本](https://github.com/cursor/plugins/tree/8519d086ddfcc39141ee186d63fb30f27e30f4fb/pstack/skills/poteto-mode) 的 10%。入口和其他文件均无单独上限。优先保留跨项目通用、能改变实际决策的规则。

两边都统计目录内的文件，包括配置和脚本。基准为 209,223 字节和 52,299 个 token，向下取整后限额为 20,922 字节和 5,229 个 token。token 按 `o200k_base` 逐文件计算后求和，实际对话用量随模型和加载内容而变。

发布前同步更新三份插件清单。运行 `python3 scripts/check.py` 检查版本、入口、显式调用设置和目录大小。安装了 `tiktoken` 后，可用 `python3 scripts/check.py --tokens` 同时检查 token 预算。

本仓库公开。请把私密信息、密钥和个人对话记录留在仓库之外。
