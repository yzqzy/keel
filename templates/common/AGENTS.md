# {{project}} Agent 规则

{{description}}。

按意图直接读 `.agents/skills/` 对应 Skill；规则先看 `.agents/contracts/`；拿不准某动作是默认做、必须问还是红线，看 [soft-rules](docs/soft-rules.md)。

## 项目形态

- {{runtime}}；入口 `./{{project}}`（等价 `{{run_cmd}}`）；命令目录只有一处（{{catalog_path}}），`--help` 是事实源。
- Skill 出判断，CLI 干机械活：域 skill 写「怎么判、按什么顺序做」，命令只做参数解析、机械处理、打印。
- 【待填】一两句项目特有的形态（有没有前端、数据放哪、外部系统是什么）。

## 事实源

1. 【待填】什么文件 / 什么系统是权威，且不许出现第二份（例：值域只在 `data/x/<日期>/catalog.csv`，由 CLI 写入）。
2. 【待填】产物落哪、原件动不动（例：写 `out/`，原件永远不改）。

## 最高频命令

```bash
./{{project}} doctor
```

完整参数见 `./{{project}} --help`。【待填】把日常最高频的 3–6 条命令从 `--help` 搬过来，每条带一句用途。

## 多 agent 默认行为

- 命中任一就拆并行，不用用户提示：≥2 条互不阻塞的子线；需要独立推理或第二意见；有明确写边界的子任务；单轮读取 / 命令量明显超预算。
- 做法：main 先出一张计划表（线 / 执行者 / 产物 / 改变 main 哪个决定）→ 直接 `herd spawn`（必带 `owns=` `output=`）或开 pane；**不问「要不要多 agents」**；main 只留拆题、授权闸门、验收、汇总。
- 单文件 / 单命令 / 单 skill / 照模板填表 / 改完立刻验证的小事 main 直做，不为占座派填充任务。
- 派活红线（授权闸门只在 main、写边界、敏感信息、验收收尾顺序）见 [契约](.agents/contracts/{{project}}-multi-agent.mdc)。

## 红线

- 未经明确要求不 `git commit` / `git push`；要求了按 [{{project}}-commit](.agents/skills/{{project}}-commit/SKILL.md) 提。
- 凭证只放本地 `.env`（已 gitignore），不进文档 / 代码 / 聊天；`.env.example` 只留空或占位。
- 【待填】项目自己的红线，一条一行，写「不许做什么」而不是「注意什么」。

## 改代码后自验

```bash
{{check_cmd}}
```

## 改 Skill 时

改 `.agents/**` 文案 → 跑 `keel check .`（skill 索引、链接、frontmatter、孤儿、文档里的命令与参数真实存在）。
