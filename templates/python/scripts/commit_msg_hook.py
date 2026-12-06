"""commit-msg 钩子：按 src/{{project}}/git/commit_message.py 校验，不过就退出 1。只用标准库，系统 python3 即可。"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from {{package}}.git.commit_message import validate  # noqa: E402


def main() -> int:
    if len(sys.argv) < 2:
        return 0
    message = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
    errors = validate(message)
    for e in errors:
        print(f"commit-msg ✗ {e}", file=sys.stderr)
    if errors:
        print("格式：type(scope): 中文摘要（首行显示宽度 ≤ 72，中文算 2 列）；正文讲为什么。不要 --no-verify。", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
