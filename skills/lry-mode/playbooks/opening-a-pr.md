# 交付与 PR

**主 Agent 拥有提交质量与 PR 说明。** 在独立分支或 Git worktree 中整理提交，剔除无关改动，拆成小而有序的提交。

- 标题采用 `type(scope): subject`，尽量点明核心符号或模块。
- 正文控制在 40 行内，按需保留 `Why`、`What changed`、`Scope`、`Tradeoffs`、`Blast Radius`、`Verification`，省略空节。`Tradeoffs` 仅说明审阅者可能追问的方案为何未采用。
- 长日志与大表放文件或附注，正文只留结论与链接。
