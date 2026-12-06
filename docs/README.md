# docs

日常操作看根 [AGENTS.md](../AGENTS.md) 与对应 skill；这里回答「为什么这么选」「怎么装怎么跑」「参考仓拿什么」。

| 目录 | 放什么 | 什么时候读 |
| --- | --- | --- |
| [adr/](adr/) | **本仓决策**：为什么这么选、必须知道的行为（一条决策一个文件，编号四位） | 改模板 / 改 check 口径 / 怀疑设计 |
| [ops/](ops/) | **本仓操作**：怎么装、怎么暴露到 pi、常见报错 | 新机器、skill 没被发现 |
| [reference/](reference/) | **外部参考**：参考仓的哪些通用件值得拿——不构成本仓规则 | 想同步参考仓的新规则、找替代做法 |
| [soft-rules.md](soft-rules.md) | **本仓规则**：每个动作的「默认 / 必须问 / 红线」 | agent 进任何 skill 之前必看 |

Agent 入口在仓库根 [AGENTS.md](../AGENTS.md)，技能与契约在 [.agents/](../.agents/README.md)。

## adr（本仓决策）

| 文档 | 用途 |
| --- | --- |
| [adr/0001-init](adr/0001-init.md) | keel = 一个 skill + 静态模板 + 纯标准库命令；吃自己的狗粮 |
| [adr/0002-skill-exposure-symlink](adr/0002-skill-exposure-symlink.md) | 用户级 `~/.agents/skills/keel` 是软链，仓内为源（pi 1.7.0 跟随软链已核实） |
| [adr/0003-commit-defaults](adr/0003-commit-defaults.md) | main、中文 conventional、首提分笔、push 须点名、不打 tag |
| [adr/0004-multi-agent-three-layers](adr/0004-multi-agent-three-layers.md) | 多 agent 三层：工具用法全局、默认行为进 AGENTS、边界进项目契约 |

## ops（本仓操作）

| 文档 | 用途 |
| --- | --- |
| [ops/setup](ops/setup.md) | 新机器初始化、`keel install`、skill 没被 pi 发现怎么查 |

## reference（外部参考）

| 文档 | 用途 |
| --- | --- |
| [reference/README](reference/README.md) | 参考仓 mdm / hp-research / lynn 的哪些通用件值得同步进模板 |
