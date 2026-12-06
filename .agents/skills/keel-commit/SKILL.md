---
name: keel-commit
description: >-
  提交规范与流程（横切，所有域共用）。用户说「提交」「commit」「分几笔」「写 commit message」「推一下」时使用。
  中文 Conventional Commits + `type(scope)`；按主题分笔、先自验、不盲 add、不捎带无关改动；未经明确要求不 commit / push，push 须点名，永不 force-push。
  不用于：改代码（各域自己）；多 agent 派活（keel-multi-agent）。
---

# keel-commit

## 任务

`type(scope): 中文摘要` + 讲「为什么」的正文。红线先于流程：**用户没明确要求就不 commit、不 push**（AGENTS.md）；push 须用户点名；`--force` 永不。
格式有机械闸：`.githooks/commit-msg` → `scripts/commit_msg_hook.py` → 规则 `src/keel/git/commit_message.py`；不过就改 message，**不要 `--no-verify`**。挂载：`python3 scripts/setup_hooks.py`。

## 口令 → 入口

| 用户说 | 做什么 | 入口 |
|---|---|---|
| 提交 / commit | 看状态 → 自验 → 分笔 → 暂存 → 扫凭证 → 写 message → 确认 | 执行 1–7 |
| 分几笔 / 怎么拆 | 一笔 = 能独立理解 / 回滚的变更；实现与测试同一笔 | 执行 3 |
| 钩子拦了 | 首行显示宽度 ≤ 72（中文算 2 列）、正文 ≤ 120、type / scope 在册 | 执行 6 |
| 推一下 / push | 用户要求才推：`git push origin main` | 执行 8 |

## 输入与默认值

- type：`feat` 新功能 / `fix` 修 bug / `perf` 性能 / `refactor` 不改行为 / `style` 格式 / `docs` 文档（含 skill、ADR）/ `test` 只动测试 / `chore` 构建、工具链、数据整理；`!` 标 BREAKING。
- scope 在册：`scaffold` / `templates` / `check` / `install` / `docs` / `skills` / `hooks` / `deps` / `tests`（与 src/keel/git/commit_message.py 同源）。多 scope 逗号 `fix(a,b)`；跨全域省略 scope；skill 用 `docs(skills)`。
- 分支 `main`（不用 master）。
- 尾注：`git config user.email` 取得到就加一行 `Co-Authored-By: pi <email>`（`pi` 固定，email 动态）；取不到就不加。
- 不打 tag / 不发版，除非项目规则要求。

## 执行（按序，别跳）

1. **看状态**：`git status`、`git diff --stat`、`git log --oneline -5`（对齐近期 scope 与措辞，不要自创风格）。
2. **先验后提**：`uv sync --extra dev && uv run pytest`。不过就不提交，先修。
3. **分笔**：按主题拆成文件集合不相交的几笔。例：一次大清理拆成 `feat`、`refactor`、`docs`、`chore(data)` 四笔，而不是一笔「大扫除」。
4. **暂存**：`git add <明确路径>`，**不要** `git add -A` / `git commit -a`；`git diff --cached --stat` 复核只有本笔的文件。
5. **扫凭证**：`git diff --cached` 里不得有 session / token / cookie / PAT 真值（`.env` 已 gitignored，但 `.env.example` / 文档 / 测试里只能留空或占位）；不写本机绝对路径。
6. **写 message**（`git commit -F -` heredoc）：首行 `type(scope): 中文摘要`，显示宽度 ≤ 72，末尾不加句号；body 讲为什么 / 影响 / 口径，每行 ≤ 120；首行与 body 之间空一行；破坏性或口径变化在 body 首行写 **BREAKING** 或「口径变化：…」并指 ADR。
7. **尾注 + 确认**：`git status` 干净、`git log -1 --stat` 文件对得上。
8. **push**：用户点名才推；普通推送 `git push origin main`。

## 必须遵守

- `git add -A`、`git commit -a`、`--no-verify`、把无关改动捎带进一笔、message 只写「更新」「修改」「fix bug」——禁止。
- 未经要求 push；`git push --force` 永不——历史改写另有流程，须用户单独确认。
- 提交构建产物、数据、下载件、凭证——禁止。
