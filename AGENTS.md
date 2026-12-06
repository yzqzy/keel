# keel Agent 规则

新项目脚手架：AGENTS / .agents 契约与技能 / ADR / 提交钩子 / 审计测试一次成型。**判断留给 skill，机械活交给 `keel new` / `check` / `install`。**

按意图直接读 `.agents/skills/` 对应 Skill；规则先看 `.agents/contracts/`；拿不准某动作是默认做、必须问还是红线，看 [soft-rules](docs/soft-rules.md)。

## 项目形态

- Python 3.12 + uv；入口 `./keel`（等价 `uv run keel`）；命令目录只有一处（src/keel/cli.py），`--help` 是事实源。
- 零运行时依赖（纯标准库）。模板是静态文件、不进包：`keel new` 从仓内 `templates/` 读。
- 三层：判断层 `.agents/skills/keel/`；机械层 `keel` 命令 + `templates/`；审计层 `keel check` + 各仓自己的两条审计测试。

## 事实源

1. 每个新仓必带什么，只在 [checklist](.agents/skills/keel/references/checklist.md)；通用层规则只在 [契约](.agents/contracts/keel-scaffold-contract.mdc)。
2. 各仓骨架的唯一来源是 `templates/`；改了模板必须重新生成演示项目跑闸（见自验）。
3. 用户级 `~/.agents/skills/keel` 是软链，仓内 `.agents/skills/keel/` 才是来源。

## 最高频命令

```bash
./keel new <名> --stack python|ts --dir .. --description "…" --domain <域>   # 生成骨架；已存在的文件不覆盖
./keel check <仓> [--tests]                                                       # 审计一个仓是否合格的 agent 协作仓
./keel install                                                                    # 把 skill 软链到 ~/.agents/skills/keel
```

完整参数见 `./keel --help`。

## 多 agent 默认行为

- 命中任一就拆并行，不用用户提示：≥2 条互不阻塞的子线；需要独立推理或第二意见；有明确写边界的子任务；单轮读取 / 命令量明显超预算。
- 做法：main 先出一张计划表（线 / 执行者 / 产物 / 改变 main 哪个决定）→ 直接 `herd spawn`（必带 `owns=` `output=`）或开 pane；**不问「要不要多 agents」**；main 只留拆题、授权闸门、验收、汇总。
- 单文件 / 单命令 / 单 skill / 照模板填表 / 改完立刻验证的小事 main 直做，不为占座派填充任务。
- 派活红线（授权闸门只在 main、写边界、敏感信息、验收收尾顺序）见 [契约](.agents/contracts/keel-multi-agent.mdc)。

## 红线

- 未经明确要求不 `git commit` / `git push`；要求了按 [keel-commit](.agents/skills/keel-commit/SKILL.md) 提。
- `keel new` 不覆盖、不嵌已有仓；不替用户定事实源与红线。
- 改 AGENTS.md / 契约 / 模板里的 commit 默认（推送语义、分支、尾注）须用户显式指令。

## 改代码后自验

```bash
uv sync --extra dev && uv run pytest
```

改了 `templates/`：两套栈各生成一个演示项目并跑各自的闸——`./keel new <名> --stack python --dir /tmp/keel-demo` 与 `./keel new <名> --stack ts --dir /tmp/keel-demo`，
然后对两个目录各跑 `./keel check <仓> --tests`（TS 那个先 `pnpm install`）。

## 改 Skill 时

改 `.agents/**` 文案 → `./keel check .`（skill 索引、链接、frontmatter、孤儿、文档里的命令与参数真实存在）。
