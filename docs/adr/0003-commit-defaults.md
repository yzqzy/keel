# 0003 commit 默认：main、中文 conventional、首提分笔、push 须点名

日期：2026-12-06 · 状态：已采纳（推送语义可在契约里由用户点名改成 hp 式）

## 决策

每个新仓从 keel 拿到的 commit 默认：

1. 分支 `main`，不用 `master`（`git init` 后 `git branch -M main`）。
2. 中文 Conventional Commits：`type(scope): 中文摘要`，首行显示宽度 ≤ 72（中文算 2 列），正文每行 ≤ 120；尾注 `Co-Authored-By: pi <email>`（`git config user.email` 取得到才加）。
3. 首提不用 GitHub 引导的英文 `first commit`（会撞钩子），按 `<名>-commit` skill 分笔：`chore` 初始化 / `feat` 最小实现 / `docs` 规则。
4. **push 须用户点名**（mdm / lynn 式）。hp-research 的「提交吧 = commit + push 一次完成」要用户明确要求才在契约与 skill 两处同步改。
5. 不 `--no-verify`、不 `git add -A` / `commit -a`、不 `--force`；不打 tag / 不发版，除非项目规则要求。

## 为什么

- 两仓规则不一致（hp 式 vs mdm 式），必须选一个默认；选更安全的那个，用户要快再改。
- 钩子是机械闸，`first commit` 绕不过去；与其每次 `--no-verify`，不如首提就按规范分笔。
- 显示宽度而非字符数：GitHub 的 72 列约定对中文天然是一半字数。

## 影响

- 各仓的 `.agents/contracts/<名>-commit.mdc`（alwaysApply 红线）与 `skills/<名>-commit/SKILL.md` 必须一致；模板已对齐。
- 规则模块（Python `commit_message.py` / TS `commit-message.ts`）与 keel 自己的同源，`tests/test_templates.py` 做parity 核对。
