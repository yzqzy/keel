# Agent assets

本目录是 Agent 技能与契约的**唯一权威**位置（无符号链接、无第二份拷贝；`~/.agents/skills/keel` 是指向本目录的软链，反过来不成立）。

- `skills/` — 各技能 `SKILL.md` 与 `references/`
- `contracts/` — 硬约束（规则优先放这里，skill 只留入口 / 动作 / 红线）

其它工具（Claude Code / Cursor / pi）要引用时指向本目录即可，**不要复制到 `.claude/` 等位置**。入口见根目录 [AGENTS.md](../AGENTS.md)。

## 阅读路径（渐进披露）

| 层 | 读什么 | 回答什么 |
| --- | --- | --- |
| L0 | 根 [AGENTS.md](../AGENTS.md) | 事实源、命令、红线、自验、多 agent 默认行为 |
| L1 | [skills/keel/SKILL.md](skills/keel/SKILL.md) | 起项目的顺序：问清 → new → 起草 → 跑闸 → check → git → 登记 |
| L2 | `skills/keel/references/` | 必带件清单、两套栈差异、踩过的坑 |
| L3 | [contracts/](contracts/)、[../docs/](../docs/README.md) | 通用层规则；决策记录（ADR）与操作手册 |

## 技能索引

| Skill | 域 | 用途 |
| --- | --- | --- |
| [keel](skills/keel/SKILL.md) | 脚手架 | 起一个新项目：必带件成型、判断件起草、闸门全绿、首提到 main |
| [keel-commit](skills/keel-commit/SKILL.md) | 提交 | 中文 Conventional Commits、分笔、先自验、未经要求不 commit / push |
| [keel-multi-agent](skills/keel-multi-agent/SKILL.md) | 多 agent | 本仓写边界与授权闸门；工具用法走全局 herd / herdr |

## 按口令找 skill

明确口令直接打开对应 Skill；拿不准才看这张表。每条都写「不用于」，边界在那儿。

| 你会怎么说 | 交谁 | 不用于 |
| --- | --- | --- |
| 起项目 / 新建项目 / 初始化项目 / 搭骨架 / 这个仓合不合格 | [keel](skills/keel/SKILL.md) | 给已有仓补一两个 skill（手写再 `./keel check`） |
| 提交 / commit / 分几笔 / 写 message / 推一下 | [keel-commit](skills/keel-commit/SKILL.md) | 改代码（各模块自己）；未经要求不 commit / push |
| 多 agents 处理 / 派活 / 派 worker / 审查 | [keel-multi-agent](skills/keel-multi-agent/SKILL.md) | 工具用法（全局 herd / herdr） |

## Skill 骨架与维护

一个域一个 skill；skill 管**判断与流程**，CLI 干机械活。骨架（新 skill 照这个写；也是 `templates/common` 里 skill 模板的依据）：

| 段 | 写什么 |
| --- | --- |
| frontmatter | `name` = 目录名；`description` = 触发词（用户会怎么说）+ 一句话做什么 + **不用于** |
| 任务 | 一两句：目的、边界；链接 references / 契约 |
| 口令 → 入口 | 用户说法 → 做什么 → 入口（references 的节号） |
| 输入与默认值 | 必给什么、缺省什么、产物落哪、耗时量级 |
| 执行 | 编号 SOP，命令照 `./keel --help`；长流程进 `references/` |
| 必须遵守 | 红线只放这里，不与 AGENTS.md 重复 |

纯规则进 [contracts/](contracts/)；长文进 `references/`。改 SKILL / references 后跑 `./keel check .`：核对技能索引覆盖全部 skill、`.agents` 内相对链接有效、frontmatter name = 目录名、`references/` 无孤儿文件。

## 契约索引

| 契约 | 内容 |
| --- | --- |
| [keel-scaffold-contract](contracts/keel-scaffold-contract.mdc) | 通用层规则：必带件、commit 默认、多 agent 三层、命名、文档分类、审计 |
| [keel-commit](contracts/keel-commit.mdc) | 提交须用户授权；中文 Conventional Commits |
| [keel-multi-agent](contracts/keel-multi-agent.mdc) | 派活红线：授权闸门只在 main、写边界、敏感信息、验收收尾顺序 |
