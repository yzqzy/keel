# 两套栈：默认与差异

| | Python | TS |
|---|---|---|
| 运行时 | Python 3.12 + uv（`.python-version` 钉 3.12） | Node ≥ 20 + pnpm 10 |
| 包 | `pyproject.toml`（hatchling；`src/<包名>/`，**包名用下划线**，命令名才用连字符） | `package.json`（`type: module`；`src/cli/…`；`pnpm-workspace.yaml` 只含 `.`） |
| 入口 | `./<名>` → `uv run <名>`；`[project.scripts]` | `./<名>` → `pnpm <名>`；`bin` 指向 dist |
| 命令目录 | `templates/python/src/{{package}}/commands.py`（argparse；`build_parser` / `command_paths` / `option_names`） | `templates/ts/src/cli/commands.ts`（`COMMANDS` 表；`commandNames` / `allKnownFlags`） |
| 自验 | `uv sync --extra dev && uv run pytest`（+ `uv run ruff check .`） | `pnpm install && pnpm check`（typecheck + vitest） |
| 钩子 | `templates/python/.githooks/commit-msg` → `templates/python/scripts/commit_msg_hook.py`（系统 python3，纯标准库，手动挂） | `templates/ts/.githooks/commit-msg` → `templates/ts/scripts/commit-msg-hook.ts`（`postinstall` 自动挂） |
| 规则模块 | `templates/python/src/{{package}}/git/commit_message.py`（与 keel 同源，有 parity 测试） | `templates/ts/src/git/commit-message.ts` |
| 审计测试 | `templates/python/tests/test_skills_audit.py` · `templates/python/tests/test_cli_catalog.py` | `templates/ts/tests/skills/skills-audit.test.ts` · `templates/ts/tests/skills/docs-commands.test.ts` |
| 坑 | 连字符项目名不能当包名；先 `uv sync --extra dev` 再 `uv run pytest`，否则会回落到全局 pytest | pnpm 10 要在 workspace 里 `allowBuilds: esbuild`；ESM 里没有 `require` |

前端：需要时加 `apps/web`（React + Mantine + Vite，规则见 `~/workspace/mdm/docs/reference/ui-conventions.md`），workspace 加一行；keel 不生成前端模板。

只有这两套栈：别的栈（Go / Rust / Astro…）先用 `--stack python` 拿通用件（common 占全部文件的 2/3），栈相关件手写，再在 ADR 0001 写明。
