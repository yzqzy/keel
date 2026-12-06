"""keel install：把本仓 .agents/skills/keel 暴露到 ~/.agents/skills/keel。

默认软链（单一来源；pi 1.7.0 的 skills.js 对软链显式 statSync 跟随，已核实）；--copy 才复制。
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path


def _source() -> Path:
    return Path(__file__).resolve().parents[2] / ".agents" / "skills" / "keel"


def install(copy: bool = False, force: bool = False) -> int:
    src = _source()
    if not (src / "SKILL.md").exists():
        print(f"✗ 本仓没有 {src}/SKILL.md", file=sys.stderr)
        return 1
    dst = Path.home() / ".agents" / "skills" / "keel"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink() and dst.resolve() == src.resolve():
        print(f"✅ 已是软链 → {src}")
        return 0
    if dst.exists() or dst.is_symlink():
        if not force:
            print(f"✗ {dst} 已存在且不指向本仓；要替换加 --force", file=sys.stderr)
            return 1
        if dst.is_symlink() or dst.is_file():
            dst.unlink()
        else:
            shutil.rmtree(dst)
    if copy:
        shutil.copytree(src, dst)
        print(f"✅ 已复制 → {dst}（第二份，改了仓里记得重新 install）")
    else:
        dst.symlink_to(src, target_is_directory=True)
        print(f"✅ 软链 {dst} → {src}")
    print("确认：下次开 pi，skills 列表里应出现 keel（本会话不会热加载）")
    return 0
