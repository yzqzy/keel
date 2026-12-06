"""提交信息规则：type(scope): 中文摘要；首行显示宽度 ≤ 72（中文算 2 列），正文每行 ≤ 120 列。

与 templates/python/src/{{project}}/git/commit_message.py 同源（tests/test_templates.py 核对两者行为一致）。
"""

from __future__ import annotations

import re
import unicodedata

TYPES = ("feat", "fix", "perf", "refactor", "style", "docs", "test", "chore")
SCOPES = ("scaffold", "templates", "check", "install", "docs", "skills", "hooks", "deps", "tests")
PATTERN = re.compile(
    r"^(?P<type>" + "|".join(TYPES) + r")(?P<brk>!)?(?:\((?P<scope>[a-z0-9/,\-]+)\))?: (?P<subject>\S.*)$"
)
EXEMPT = re.compile(r"^(Merge |Revert |fixup! |squash! |amend! |Reapply )")
CO_AUTHOR = re.compile(r"^Co-Authored-By: [^<>]+ <[^<>\s]+>$")


def display_width(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in s)


def validate(message: str) -> list[str]:
    """返回错误列表；空列表 = 通过。"""
    lines = [ln for ln in message.replace("\r\n", "\n").split("\n") if not ln.startswith("#")]
    first = next((ln for ln in lines if ln.strip()), "")
    if not first:
        return ["提交信息为空"]
    if EXEMPT.match(first):
        return []
    m = PATTERN.match(first)
    if not m:
        return [f"首行格式 type(scope): 中文摘要，实际：{first!r}", f"type 只能是 {' / '.join(TYPES)}"]
    errors: list[str] = []
    if display_width(first) > 72:
        errors.append(f"首行显示宽度 {display_width(first)} > 72（中文算 2 列）")
    if m.group("subject").rstrip().endswith(("。", ".")):
        errors.append("摘要末尾不加句号")
    for s in (m.group("scope") or "").split(","):
        if s and s not in SCOPES:
            errors.append(f"scope {s!r} 不在册：{' / '.join(SCOPES)}（跨全域就省略 scope）")
    rest = lines[lines.index(first) + 1 :] if first in lines else []
    body = [ln for ln in rest if ln.strip()]
    if body and rest.index(body[0]) == 0:
        errors.append("首行与 body 之间要空一行")
    for ln in rest:
        if not ln.strip():
            continue
        if display_width(ln) > 120:
            errors.append(f"这一行显示宽度 {display_width(ln)} > 120：换行拆开")
        if ln.startswith("Co-Authored-By: ") and not CO_AUTHOR.match(ln):
            errors.append("Co-Authored-By 要写成「名字 <email>」")
    return errors
