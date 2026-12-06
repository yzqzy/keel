"""文档一致性：AGENTS / README / skills / docs 里用反引号写的 `{{project}} …` 命令与参数必须真实存在。"""

import re
from pathlib import Path

from {{package}}.commands import PROG, build_parser, command_paths, option_names

ROOT = Path(__file__).resolve().parents[1]
DOCS = [
    ROOT / "AGENTS.md",
    ROOT / "README.md",
    *sorted((ROOT / ".agents").rglob("*.md")),
    *sorted((ROOT / ".agents" / "contracts").glob("*.mdc")),
    *sorted((ROOT / "docs").rglob("*.md")),
]
CMD_RE = re.compile(r"`[^`\n]*?(?:(?:pnpm|uv run) |\./)?\b" + re.escape(PROG) + r" ((?:--[a-z-]+ )?[a-z][a-z-]*(?: [a-z][a-z-]+)?)([^`\n]*)`")
PLACEHOLDER = re.compile(r"[A-Z<>{}]")


def _docs() -> list[Path]:
    return [d for d in DOCS if d.exists()]


def test_every_documented_command_exists():
    paths = set(command_paths(build_parser()))
    checked = 0
    for doc in _docs():
        text = doc.read_text(encoding="utf-8")
        for m in CMD_RE.finditer(text):
            cmd = m.group(1).strip()
            if PLACEHOLDER.search(cmd) or cmd.startswith("--"):
                continue
            assert cmd in paths, f"{doc.relative_to(ROOT)} 写了不存在的命令：{PROG} {cmd}"
            checked += 1
    assert checked >= 2, "AGENTS / README 至少应写到 doctor 两次，否则审计没意义"


def test_every_documented_flag_exists():
    opts = option_names(build_parser())
    for doc in _docs():
        text = doc.read_text(encoding="utf-8")
        for m in CMD_RE.finditer(text):
            cmd = m.group(1).strip()
            for flag in re.findall(r"(--[a-z][a-z-]*)", m.group(2) or ""):
                assert f"{cmd} {flag}" in opts, f"{doc.relative_to(ROOT)}：{PROG} {cmd} 没有参数 {flag}"


def test_catalog_has_doctor():
    assert "doctor" in command_paths(build_parser())
