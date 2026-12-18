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

**只对本次请求生效。** 引用命令、询问用法或在之前的消息中调用过，都不会激活模式。插件不注册常驻规则、启动钩子或后台服务。

## 分工与验收

主代理先确定交付物和完成条件。调研只读，发布需要授权。

如果一开始就有这项需求，代码该怎样组织？主代理据此确定核心数据结构，再委派实现。执行者先去掉相关冗余，再用最小改动实现所需逻辑。审查时，主代理还要看维护者能否轻松读懂这段代码。

除小事、用户要求单独完成或无法委派的情况外，主代理会把执行工作交给子代理。独立任务并行，涉及同一处写入的任务依次进行。子代理按约定范围交付证据，不转派任务或追加验收条件。

主代理亲自审查改动或原始来源，核实关键结果。多次尝试都失败时，先检查共同假设。达到目标后停止，由主代理给出结论并注明未确认的部分。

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

## 维护

版本 `0.3.1` 的全部规则集中在 [SKILL.md](skills/lry-mode/SKILL.md)。Cursor 和 Antigravity 通过 `disable-model-invocation: true` 关闭隐式调用，Codex 使用 [agents/openai.yaml](skills/lry-mode/agents/openai.yaml)。

按 `o200k_base` 统计，入口最多 260 个 token，全部规则合计不超过 7 KB 和 1,600 个 token。

发布前同步更新三份插件清单。运行 `python3 scripts/check.py` 检查版本、入口、显式调用设置和目录大小。安装了 `tiktoken` 后，可用 `python3 scripts/check.py --tokens` 同时检查 token 预算。

本仓库公开。请把私密信息、密钥和个人对话记录留在仓库之外。
