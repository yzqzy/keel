"""把 core.hooksPath 指到仓内 .githooks（版本可控）。非 git 仓 / 已指向别处的克隆不动；幂等。"""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if not (ROOT / ".git").exists():
    print("hooks: 非 git 仓，跳过")
    raise SystemExit(0)
try:
    current = subprocess.run(["git", "config", "core.hooksPath"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
except subprocess.CalledProcessError:
    current = ""
if current == ".githooks":
    print("hooks: 已指向 .githooks")
    raise SystemExit(0)
if current:
    print(f"hooks: core.hooksPath 已指向 {current}，不覆盖（要启用仓内钩子：git config core.hooksPath .githooks）")
    raise SystemExit(0)
subprocess.run(["git", "config", "core.hooksPath", ".githooks"], cwd=ROOT, check=True)
print("hooks: core.hooksPath → .githooks（commit-msg 校验已启用）")
