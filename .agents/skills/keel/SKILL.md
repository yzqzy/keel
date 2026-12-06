---
name: keel
description: >-
  起一个新项目：把空目录变成 agent 协作仓（AGENTS / .agents 契约与技能 / ADR / 提交钩子 / 审计测试 / git init 到 main）。
  用户说「起项目」「新建项目」「初始化项目」「搭个骨架」「keel」时使用。机械活交给 keel new / check / install；
  事实源、红线、域 skill 由 agent 起草。
  不用于：在已有仓里补一两个 skill（照 .agents/README 的骨架手写再 keel check）；改 keel 自己（各模块）；提交（keel-commit）。
---

# keel

## 任务

把「一个空目录」变成「agent 协作仓」：必带件一次成型（`keel new`），判断件按本仓情况起草（agent），闸门全绿（`keel check`），
再按 keel-commit 分笔首提、main 分支推送（须点名）。通用规则在 [契约](../../contracts/keel-scaffold-contract.mdc)；
必带件清单见 [checklist.md](references/checklist.md)；栈差异见 [stacks.md](references/stacks.md)；踩过的坑见 [pitfalls.md](references/pitfalls.md)。

## 口令 → 入口

| 用户说 | 做什么 | 入口 |
|---|---|---|
| 起项目 / 新建项目 / 初始化项目 / 搭骨架 | 问清四件事 → `keel new` → 起草判断件 → 跑闸 → `keel check` → git → 登记 | 执行 1–8 |
| 给 xx 仓补 skill / 契约 | 不跑 `keel new`（它给新项目用）；照骨架手写，再 `./keel check <仓>` | 执行 6 |
| 这个仓合不合格 / 审计一下 | `./keel check <仓> --tests` | 执行 6 |
| keel 装进 pi | `./keel install`（软链到 ~/.agents/skills/keel） | 仅首次 |

## 输入与默认值

- 必给：项目名（小写字母 / 数字 / 连字符；也是命令名与 skill 前缀）、栈（`python` | `ts`）、一句话描述、核心域名（第一个 skill 叫什么）。
- 默认：目录 `../<名>`（与兄弟仓平级，**不在当前仓里**）；域 `core`；分支 `main`；remote `git@github.com:yzqzy/<名>.git`（用户给了用用户的）；
  多 agent 薄层每个仓都带；推送须点名。
- 一次问完，每项附默认值；用户说「默认」就按上面来。

## 执行（按序）

1. **确认四件事**：名、栈、一句话描述、核心域；顺带确认目录与 remote。
2. **生成骨架**：`./keel new <名> --stack <python|ts> --dir <父目录> --description "…" --domain <域>`。已存在的文件会跳过并提示。
3. **起草判断件**（agent 的活，把所有【待填】填掉）：
   - `AGENTS.md`：项目形态（删掉不适用的那句）、事实源、最高频命令（从 `--help` 搬 3–6 条）、红线；自验段已按栈填好。
   - `.agents/skills/<名>-<域>/SKILL.md` 与 `contracts/<名>-<域>-contract.mdc`：按用户描述写口令→入口、输入与默认值、SOP、硬约束。
   - `contracts/<名>-multi-agent.mdc` 与 `skills/<名>-multi-agent/SKILL.md`：填授权闸门清单与写边界表（两处同步）。
   - `docs/soft-rules.md` 域表；`docs/adr/0001-init.md`（为什么这个栈 / 结构）；`.agents/README.md`、`docs/README.md` 的【待填】。
   - 全仓 `grep -rn 待填` 归零；确实还不确定的，改成明确的 `TODO(问用户)：…` 并在收口报告里列出。
4. **装依赖跑闸**：Python `uv sync --extra dev && uv run pytest && uv run ruff check .`；TS `pnpm install && pnpm check`。红了先修。
5. **git**：`git init` → `git branch -M main` → 挂钩子（`python3 scripts/setup_hooks.py` / `node scripts/setup-hooks.mjs`）→ 首提分笔
   （`chore` 初始化 / `feat` 最小 CLI / `docs` 规则）→ `git remote add origin …`。
6. **审计**：`./keel check <仓> --tests` 全绿。
7. **推送须用户点名**：`git push -u origin main`。
8. **收口**：报告路径、已带件、未填项；在 `~/workspace/README.md` 登记一行（目录 / 归属 / 分类 / 说明 / 技术栈 / 远程），计数 +1。

## 必须遵守

- 不在已有仓里套 `keel new`（它是给新项目的；补件手写）。
- 不覆盖已存在文件（`keel new` 会跳过并提示）；不替用户定事实源与红线——起草后让用户改。
- 分支 `main`；首提不用英文 `first commit`（撞钩子）；推送须点名。
- 新仓必须带：commit skill + 契约 + 钩子、multi-agent skill + 契约、两条审计测试；缺一个不算完成。
