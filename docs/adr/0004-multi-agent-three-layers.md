# 0004 多 agent 三层：工具用法全局、默认行为进 AGENTS、边界进项目契约

日期：2026-12-06 · 状态：已采纳

## 决策

每个新仓带**薄薄一层**多 agent 约定，三层各管各的：

| 层 | 放哪 | 内容 |
|---|---|---|
| 工具用法 | 全局 `herd` / `herdr` skill（已有） | spawn / accept / close / pane 怎么调；**不进项目** |
| 默认行为 | `AGENTS.md` 固定一段 | 何时拆、计划表、`herd spawn` 必带 `owns=` `output=`、main 只留拆题 / 闸门 / 验收 / 汇总、不问要不要多 agents、小事 main 直做 |
| 项目边界 | `<名>-multi-agent` skill + `<名>-multi-agent.mdc` + `docs/soft-rules.md` | 授权闸门清单、目录 / 数据写边界、敏感信息、验收收尾顺序 |

## 为什么

- hp-research 的契约已经证明「只管派活出去之后不许干什么」是项目层最该写的东西，而且每个仓都不一样；通用的派活协议复制 35 份只会漂移。
- AGENTS.md 是 pi 真正读的入口（`.mdc` 它不读），默认行为放那里才生效。
- 每个仓都带的成本约 60 行，可忽略；不带的话 agent 会在小仓里也问「要不要多 agents」，或在有写边界的大仓里乱派。

## 影响

- skill 与契约两处同步改（checklist 与契约都写了）。
- 单仓不需要多 agent 时，不删这层，只在 soft-rules 里写「默认不拆」。
