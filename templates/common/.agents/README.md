# Agent assets

本目录是 Agent 技能与契约的**唯一权威**位置（无符号链接、无第二份拷贝）。

- `skills/` — 各技能 `SKILL.md` 与 `references/`
- `contracts/` — 硬约束（规则优先放这里，skill 只留入口 / 动作 / 红线）

其它工具（Claude Code / Cursor / pi）要引用时指向本目录即可，**不要复制到 `.claude/` 等位置**。入口见根目录 [AGENTS.md](../AGENTS.md)。

## 阅读路径（渐进披露）

按需往下读，上层不重复下层内容：

| 层 | 读什么 | 回答什么 |
| --- | --- | --- |
| L0 | 根 [AGENTS.md](../AGENTS.md) | 事实源、命令、红线、自验、多 agent 默认行为 |
| L1 | [skills/{{project}}-{{domain}}/SKILL.md](skills/{{project}}-{{domain}}/SKILL.md) | 怎么判、怎么输出 |
| L2 | `skills/<name>/references/` | 来源与产物、判据、排查手册 |
| L3 | [contracts/](contracts/)、[../docs/](../docs/README.md) | 硬约束；决策记录（ADR）与操作手册 |

## 技能索引

| Skill | 域 | 用途 |
| --- | --- | --- |
| [{{project}}-{{domain}}](skills/{{project}}-{{domain}}/SKILL.md) | {{domain}} | 【待填】一句话 |
| [{{project}}-commit](skills/{{project}}-commit/SKILL.md) | 提交 | 中文 Conventional Commits、分笔、先自验、未经要求不 commit / push |
| [{{project}}-multi-agent](skills/{{project}}-multi-agent/SKILL.md) | 多 agent | 本仓写边界与授权闸门；工具用法走全局 herd / herdr |

## 按口令找 skill

明确口令直接打开对应 Skill；拿不准才看这张表。每条都写「不用于」，边界在那儿。

| 你会怎么说 | 交谁 | 不用于 |
| --- | --- | --- |
| 【待填】这个域的核心口令 | [{{project}}-{{domain}}](skills/{{project}}-{{domain}}/SKILL.md) | 【待填】 |
| 提交 / commit / 分几笔 / 写 message / 推一下 | [{{project}}-commit](skills/{{project}}-commit/SKILL.md) | 改代码（各域自己）；未经要求不 commit / push |
| 多 agents 处理 / 派活 / 派 worker / 审查 | [{{project}}-multi-agent](skills/{{project}}-multi-agent/SKILL.md) | 工具用法（全局 herd / herdr） |

## Skill 骨架与维护

一个域一个 skill；skill 管**判断与流程**，CLI 干机械活。骨架（新 skill 照这个写）：

| 段 | 写什么 |
| --- | --- |
| frontmatter | `name` = 目录名；`description` = 触发词（用户会怎么说）+ 一句话做什么 + **不用于** |
| 任务 | 一两句：目的、边界；链接 references / 契约 |
| 口令 → 入口 | 用户说法 → 做什么 → 入口（references 的节号） |
| 输入与默认值 | 必给什么、缺省什么、产物落哪、耗时量级 |
| 执行 | 编号 SOP，命令照 `./{{project}} --help`；长流程进 `references/` |
| 必须遵守 | 红线只放这里，不与 AGENTS.md 重复 |

纯规则进 [contracts/](contracts/)；长文进 `references/`。改 SKILL / references 后跑 `keel check .`：核对技能索引覆盖全部 skill、`.agents` 内相对链接有效、frontmatter name = 目录名、`references/` 无孤儿文件。

## 契约索引

| 契约 | 内容 |
| --- | --- |
| [{{project}}-{{domain}}-contract](contracts/{{project}}-{{domain}}-contract.mdc) | 【待填】硬约束：口径、来源与降级、输出格式、红线 |
| [{{project}}-commit](contracts/{{project}}-commit.mdc) | 提交须用户授权；中文 Conventional Commits |
| [{{project}}-multi-agent](contracts/{{project}}-multi-agent.mdc) | 派活红线：授权闸门只在 main、写边界、敏感信息、验收收尾顺序 |
