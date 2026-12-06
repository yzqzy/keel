# 新机器初始化

## 有序步骤

| 步 | 命令 | 验收 |
| --- | --- | --- |
| 1 | 装 uv：`curl -LsSf https://astral.sh/uv/install.sh \| sh` | `uv --version` 有输出 |
| 2 | 进仓：`uv sync --extra dev`（自动装 Python 3.12） | `.venv/` 出现，无报错 |
| 3 | `./keel doctor` | 模板目录齐、软链状态、Python 版本 |
| 4 | `python3 scripts/setup_hooks.py`（启用 commit-msg 校验） | 打印 `core.hooksPath → .githooks` |
| 5 | `./keel install`（把 skill 软链到 `~/.agents/skills/keel`） | 打印 `✅ 软链 … → …/keel/.agents/skills/keel` |
| 6 | `uv run pytest` | 全绿 |
| 7 | 端到端：先 `./keel new <名> --stack python --dir /tmp/keel-demo`，再 `./keel check <仓> --tests` | `0 失败` |

## 常见报错

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 下个 pi 会话 skills 列表里没有 keel | 软链没建 / 建到了别处 | `./keel install`；`ls -la ~/.agents/skills/keel` 看指向 |
| `keel check` 报 `core.hooksPath=(未设)` | 钩子没挂 | 在目标仓跑它的 `scripts/setup_hooks.*` |
| `keel new` 提示「N 个已存在跳过」 | 目录里已有同名文件 | 这是有意的（不覆盖）；要重来就先清目录 |
| 演示项目 `uv run pytest` 报找不到包 | 没 `uv sync --extra dev`，回落到全局 pytest | 先 sync |
| `keel check --tests` 超时 | 目标仓首次装依赖 | 先在目标仓跑一次它自己的 check |

## 入口两种，等价

`./keel <cmd>`（仓内可执行，直跑 src）与 `uv run keel <cmd>`。想裸敲 `keel`：`ln -s "$PWD/keel" ~/.local/bin/keel`。
