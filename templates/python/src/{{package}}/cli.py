"""{{project}} 入口：解析参数 → 分发 → 打印 → 退出码。0 正常 / 1 有失败 / 2 用法错误。"""

from __future__ import annotations

import platform
import subprocess
import sys
from pathlib import Path

from . import __version__
from .commands import PROG, build_parser


def doctor() -> int:
    print(f"{PROG} {__version__} · Python {platform.python_version()} ({platform.machine()})")
    root = Path(__file__).resolve().parents[2]
    if (root / ".git").exists():
        cur = subprocess.run(["git", "config", "core.hooksPath"], cwd=root, capture_output=True, text=True).stdout.strip()
        print("   ✅ 提交钩子已挂（.githooks）" if cur == ".githooks" else f"   ⚠ core.hooksPath={cur or '(未设)'}；启用：python3 scripts/setup_hooks.py")
    # 【待填】依赖导入检查、外部工具探测
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.cmd == "doctor":
        return doctor()
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
