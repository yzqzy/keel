"""skill 审计：frontmatter name = 目录名；索引覆盖全部 skill；.agents 内相对链接有效；references/ 无孤儿文件。"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".agents"
SKILLS = AGENTS / "skills"
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def _skill_dirs() -> list[Path]:
    return sorted(d for d in SKILLS.iterdir() if d.is_dir()) if SKILLS.exists() else []


def _agent_docs() -> list[Path]:
    docs = [ROOT / "AGENTS.md", AGENTS / "README.md", *AGENTS.rglob("*.md"), *AGENTS.rglob("*.mdc")]
    return [d for d in docs if d.exists()]


def test_frontmatter_name_equals_dir():
    for d in _skill_dirs():
        text = (d / "SKILL.md").read_text(encoding="utf-8")
        m = re.search(r"^name:\s*(\S+)\s*$", text, re.M)
        assert m, f"{d.name}/SKILL.md 缺 frontmatter name"
        assert m.group(1) == d.name, f"{d.name}/SKILL.md 的 name={m.group(1)} 与目录名不一致"
        assert re.search(r"^description:", text, re.M), f"{d.name}/SKILL.md 缺 description"


def test_index_covers_every_skill():
    if not _skill_dirs():
        return
    index = (AGENTS / "README.md").read_text(encoding="utf-8")
    for d in _skill_dirs():
        assert f"{d.name}/SKILL.md" in index, f".agents/README.md 技能索引漏了 {d.name}"


def test_relative_links_resolve():
    for doc in _agent_docs():
        text = doc.read_text(encoding="utf-8")
        for link in LINK_RE.findall(text):
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (doc.parent / link.split("#")[0]).resolve()
            assert target.exists(), f"{doc.relative_to(ROOT)} 的链接失效：{link}"


def test_no_orphan_reference_files():
    for d in _skill_dirs():
        refs = d / "references"
        if not refs.is_dir():
            continue
        text = (d / "SKILL.md").read_text(encoding="utf-8")
        for f in refs.iterdir():
            assert f.name in text, f"{d.name}/references/{f.name} 没有被 SKILL.md 引用（孤儿文件）"
