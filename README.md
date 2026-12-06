# keel

新项目脚手架：AGENTS / .agents 契约与技能 / ADR / 提交钩子 / 审计测试一次成型。判断留给 skill，机械活交给 `keel new` / `check`。

```bash
uv sync --extra dev && uv run pytest   # 装依赖 + 自验
./keel doctor
```

- 自检：`./keel doctor` · 规则与红线：[AGENTS.md](AGENTS.md) · 技能与契约：[.agents/](.agents/README.md) · 决策与手册：[docs/](docs/README.md)
- 新机器从零装：[docs/ops/setup.md](docs/ops/setup.md)
- 怎么用：对 pi 说「起项目 / 初始化项目」→ 走 [keel skill](.agents/skills/keel/SKILL.md)；或直接 `./keel new <名> --stack python --dir ..`
