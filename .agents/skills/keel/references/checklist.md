# 每个新仓必带件清单

`keel check` 按这张表审；✅ 缺一不可，◇ 可选。通用规则在 [契约](../../../contracts/keel-scaffold-contract.mdc)。

| 类 | 件 |
|---|---|
| 入口 | ✅ `AGENTS.md`（项目形态 / 事实源 / 命令 / 多 agent 默认行为 / 红线 / 自验 / 改 Skill 时）· ✅ `README.md` · ◇ `CLAUDE.md`（只指路，不复制规则） |
| 规则 | ✅ `.agents/README.md`（L0–L3 阅读路径 / 索引 / 按口令 / 骨架 / 契约索引）· ✅ `docs/soft-rules.md`（默认 / 必须问 / 红线） |
| 技能 | ✅ `<名>-commit` · ✅ `<名>-multi-agent` · ✅ `<名>-<核心域>`（骨架）· ◇ `<名>-router`（skill > 8 个再加） |
| 契约 | ✅ `<名>-commit.mdc` · ✅ `<名>-multi-agent.mdc` · ✅ `<名>-<域>-contract.mdc` |
| 文档 | ✅ `docs/README.md`（adr / ops / reference 分类）· ✅ `docs/adr/0001-init.md` · ✅ `docs/ops/setup.md` · ◇ `docs/reference/` |
| 工程闸 | ✅ `.githooks/commit-msg` + 规则模块 + 挂载脚本 + 规则测试 · ✅ `check`（TS `pnpm check` / Python `uv run pytest`）· ✅ `doctor` · ✅ `.env.example` · ✅ `.gitignore`（含 `.env`） |
| 审计测试 | ✅ skill 资产（索引 / 链接 / frontmatter / 孤儿）· ✅ 文档里的命令与参数真实存在 |
| 收尾 | ✅ 分支 main · ✅ 首提分笔（中文 conventional）· ✅ 推送（须点名）· ✅ `~/workspace/README.md` 登记 |

## 参考仓：挑件不抄结构

| 仓 | 拿什么 | 不拿什么 |
|---|---|---|
| `~/workspace/mdm` | AGENTS 分节、`.agents/README` 阅读路径、`docs-commands` / `skills-audit` 测试、commit 钩子（TS） | 业务 skill、admin/取数适配层 |
| `~/workspace/hp-research` | `skill-audit --strict` 的文档腐烂检测（反引号路径、相对链接、产物认领）、multi-agent 契约与线级预算、`plain-chinese` 白话契约、`soft-rules` 表 | 60 多个业务 skill 的结构、Cloudflare 发站流程 |
| `~/workspace/lynn` | 同一套规范落到 Python / uv 的样子（keel Python 模板的来源） | 去水印业务 |

改了参考仓的通用件（审计测试、钩子规则）要回头同步 keel 模板——两边都有测试，漏了会在 `keel check --tests` 里露出来。
