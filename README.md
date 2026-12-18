# LRY Agent

面向 **Codex、Cursor 和 Antigravity** 的个人插件。三个客户端使用同一份 [skills/](skills/) 源码。初始版本只包含 [lry-help](skills/lry-help/SKILL.md)，用于确认插件是否加载、查看已有技能。后续按需添加工作流。

## 试用

以下本地命令在克隆后的仓库根目录执行。安装后新建会话，选择 `lry-help`，询问“LRY Agent 目前提供哪些技能？”。

### Codex

```sh
codex plugin marketplace add "$PWD"
codex plugin add lry-agent@lry-plugins
codex plugin list --marketplace lry-plugins
```

在会话里输入 `$` 搜索 `lry-help`。插件索引见 [marketplace.json](.agents/plugins/marketplace.json)。

### Cursor

使用支持从仓库导入插件的 Cursor 版本时，选择本仓库根目录中的 [插件清单](.cursor-plugin/plugin.json)。也可以只在一个项目里试用技能。在该项目的 `.cursor/skills/` 下为需要的技能建立软链接。以下为 macOS 和 Linux 示例，已有同名目录时不做修改。

```sh
project="/path/to/project"
if [ -d "$project" ]; then
  dest="$project/.cursor/skills"
  mkdir -p "$dest"
  for skill in "$PWD"/skills/*; do
    name=$(basename "$skill")
    if [ -f "$skill/SKILL.md" ] && [ ! -e "$dest/$name" ] && [ ! -L "$dest/$name" ]; then
      ln -s "$skill" "$dest/$name"
    fi
  done
fi
```

将示例路径换成已有项目路径。在会话中输入 `/` 搜索技能名。链接指向本地仓库，请勿将个人机器的绝对路径提交到其他项目。

### Antigravity

已安装 `agy` 时可使用本地插件命令。

```sh
agy plugin validate .
agy plugin install "$PWD"
```

也可按[官方插件说明](https://antigravity.google/docs/plugins)将完整插件放在目标工作区的 `.agents/plugins/lry-agent/`。插件清单见 [plugin.json](.antigravity-plugin/plugin.json)。

## 新增技能

在 `skills/` 下建立与技能同名的文件夹。比如 `skills/lry-review/SKILL.md` 可以这样写。

```markdown
---
name: lry-review
description: "用户请求检查当前改动的回归风险时使用。"
---

检查本次改动和相关用例。先说明可以复现的风险，附文件位置和复现步骤。
只审查，不改动文件。
```

这段示例尚未注册。新增技能无需逐个平台修改清单。若客户端缓存了已安装版本，发布更新时同步三个清单的版本号并刷新安装。

## 检查框架

```sh
python3 scripts/check.py
```

脚本只使用 Python 标准库，检查插件名、版本一致性、索引、技能目录与基本字段。运行通过后，仍需在目标客户端确认新技能的触发效果。公开仓库只存可公开的技能与示例。个人资料和密钥应保留在插件目录之外。
