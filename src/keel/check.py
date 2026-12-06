"""keel check：审计一个仓是不是合格的 agent 协作仓。

看八件事，全绿才算：必带件、skill frontmatter / 索引覆盖 / 相对链接 / references 孤儿、反引号里的仓内路径还存在、
提交钩子已挂、分支是 main、项目的两条审计测试在。--tests 时连它们一起跑。
"""

from __future__ import annotations

import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

REQUIRED = ("AGENTS.md", "README.md", ".agents/README.md", "docs/README.md", ".gitignore")
# 按文件名模式全仓找（各仓放的位置不同：mdm 在 src/cli/，keel 模板在 tests/）
AUDIT_TESTS = {
    "python": (("test_skills_audit.py", "test_*skills_audit*.py"), ("test_cli_catalog.py", "test_*cli_catalog*.py")),
    "ts": (("skills-audit", "*skills-audit*.test.ts"), ("docs-commands", "*docs-commands*.test.ts")),
}
LINK_RE = re.compile(r"(?<!\[)\]\(([^)\s]+)(?:#[^)]*)?\)")
PATH_RE = re.compile(
    r"`((?:\.{1,2}/|src/|scripts/|tests/|docs/|\.agents/|apps/|packages/|data/|templates/)[A-Za-z0-9_.\-{}/]*[A-Za-z0-9_}]"
    r"(?:\.(?:md|mdc|ts|tsx|js|mjs|cjs|py|json|ya?ml|toml|sh|csv|txt)))`"
)
SKIP_PATH_WORDS = ("{{", "<", " ", "*")
SKIP_PATH_PREFIX = ("data/", "tmp/", "archive/")  # 生成产物 / 过程件，不查腐烂


@dataclass
class Issue:
    level: str  # ok | warn | fail
    text: str


def _ok(t: str) -> Issue:
    return Issue("ok", t)


def _warn(t: str) -> Issue:
    return Issue("warn", t)


def _fail(t: str) -> Issue:
    return Issue("fail", t)


def _walk(root: Path, rel: str, exts: tuple[str, ...]) -> list[Path]:
    base = root / rel
    if not base.exists():
        return []
    return sorted(p for p in base.rglob("*") if p.is_file() and p.suffix in exts and "node_modules" not in p.parts)


def _docs(root: Path) -> list[Path]:
    """只审「必须是现状」的文档：AGENTS / README / .agents / docs 的 README·ops·soft-rules。
    adr 是历史记录、reference 描述别的仓、learning / decks 是材料——不查它们的反引号路径。"""
    files = [root / "AGENTS.md", root / "README.md", root / "docs" / "README.md", root / "docs" / "soft-rules.md"]
    files += _walk(root, ".agents", (".md", ".mdc"))
    files += _walk(root, "docs/ops", (".md",))
    return [f for f in files if f.exists()]


def _links_broken(root: Path) -> list[str]:
    broken = []
    for doc in _docs(root):
        for t in LINK_RE.findall(doc.read_text(encoding="utf-8", errors="replace")):
            if t.startswith(("http://", "https://", "mailto:", "#", "...", "…")) or "=" in t:
                continue
            target = (doc.parent / unquote(t.split("#")[0])).resolve()  # 链接可能 URL 编码（%20）
            if not target.exists():
                broken.append(f"{doc.relative_to(root)} → {t}")
    return broken


def _backtick_paths_missing(root: Path) -> list[str]:
    missing = []
    for doc in _docs(root):
        for raw in PATH_RE.findall(doc.read_text(encoding="utf-8", errors="replace")):
            if any(w in raw for w in SKIP_PATH_WORDS) or raw.startswith(SKIP_PATH_PREFIX):
                continue
            cands = (root / raw, doc.parent / raw)
            if not any(c.exists() for c in cands):
                missing.append(f"{doc.relative_to(root)} → {raw}")
    return missing


def _git(root: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=False).stdout.strip()
    except OSError:
        return ""


def _detect_stack(root: Path) -> str | None:
    if (root / "pyproject.toml").exists():
        return "python"
    if (root / "package.json").exists():
        return "ts"
    return None


def _run_tests(root: Path, stack: str) -> Issue:
    cmds = {
        "python": ["uv", "run", "pytest", *AUDIT_TESTS["python"]],
        "ts": ["pnpm", "exec", "vitest", "run", "tests/skills"],
    }
    try:
        proc = subprocess.run(cmds[stack], cwd=root, capture_output=True, text=True, timeout=600, check=False)
    except (OSError, subprocess.TimeoutExpired) as e:
        return _fail(f"审计测试没跑起来：{e}")
    tail = (proc.stdout + proc.stderr).strip().splitlines()[-1:] or [""]
    return _ok(f"项目审计测试通过（{tail[0][:80]}）") if proc.returncode == 0 else _fail(f"项目审计测试失败：{tail[0][:160]}")


def check(repo: str = ".", run_tests: bool = False) -> int:
    root = Path(repo).expanduser().resolve()
    issues: list[Issue] = []
    if not root.is_dir():
        print(f"✗ 不是目录：{root}", file=sys.stderr)
        return 2

    for rel in REQUIRED:
        issues.append(_ok(f"必带件 {rel}") if (root / rel).exists() else _fail(f"缺必带件 {rel}"))
    gi = root / ".gitignore"
    if gi.exists() and ".env" not in gi.read_text(encoding="utf-8", errors="replace"):
        issues.append(_fail(".gitignore 没有忽略 .env"))
    if (root / ".githooks").exists():
        issues.append(_ok("提交钩子目录 .githooks/"))
        if (root / ".git").exists():
            cur = _git(root, "config", "core.hooksPath")
            issues.append(_ok("core.hooksPath → .githooks") if cur == ".githooks" else _fail(f"core.hooksPath={cur or '(未设)'}，跑 setup-hooks 脚本挂上"))
    else:
        issues.append(_warn("没有 .githooks/（提交信息无机械闸）"))
    if (root / ".git").exists():
        branch = _git(root, "branch", "--show-current")
        issues.append(_ok(f"分支 {branch}") if branch == "main" else _warn(f"分支是 {branch or '(无)'}，不是 main"))

    skills_dir = root / ".agents" / "skills"
    skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir()) if skills_dir.is_dir() else []
    if not skill_dirs:
        issues.append(_fail(".agents/skills/ 下没有 skill"))
    index = ""
    for idx in ((root / ".agents" / "README.md"), (root / ".agents" / "skills" / "README.md")):  # hp-research 的索引在 skills/README.md
        if idx.exists():
            index += idx.read_text(encoding="utf-8", errors="replace")
    for d in skill_dirs:
        sk = d / "SKILL.md"
        if not sk.exists():
            issues.append(_fail(f"skills/{d.name}/ 没有 SKILL.md"))
            continue
        text = sk.read_text(encoding="utf-8", errors="replace")
        fm = re.match(r"^---\n(.*?)\n---", text, re.S)
        name = re.search(r"^name:\s*(\S+)\s*$", fm.group(1), re.M).group(1) if fm and re.search(r"^name:\s*(\S+)\s*$", fm.group(1), re.M) else None
        if not fm:
            issues.append(_fail(f"skills/{d.name}/SKILL.md 无 frontmatter"))
        elif name != d.name:
            issues.append(_fail(f"skills/{d.name}/SKILL.md 的 name={name} ≠ 目录名"))
        elif not re.search(r"^description:\s*\S", fm.group(1), re.M):
            issues.append(_fail(f"skills/{d.name}/SKILL.md 缺 description"))
        else:
            issues.append(_ok(f"skill {d.name} frontmatter"))
        if f"{d.name}/SKILL.md" not in index:
            issues.append(_fail(f".agents/README.md 索引漏了 {d.name}"))
        refs = d / "references"
        if refs.is_dir():
            corpus = text + "".join(f.read_text(encoding="utf-8", errors="replace") for f in refs.glob("*.md"))
            orphans = [f.name for f in refs.glob("*.md") if f.name not in corpus]
            if orphans:
                issues.append(_fail(f"skills/{d.name}/references 孤儿：{', '.join(orphans)}"))

    for b in _links_broken(root):
        issues.append(_fail(f"链接失效 {b}"))
    for m in _backtick_paths_missing(root):
        issues.append(_fail(f"反引号路径不存在 {m}"))
    if not any(i.level == "fail" and i.text.startswith(("链接失效", "反引号路径")) for i in issues):
        issues.append(_ok("文档相对链接与反引号路径"))

    stack = _detect_stack(root)
    if stack:
        for label, pattern in AUDIT_TESTS[stack]:
            found = [f for f in root.rglob(pattern) if "node_modules" not in f.parts and ".venv" not in f.parts]
            issues.append(_ok(f"审计测试 {found[0].relative_to(root)}") if found else _fail(f"缺审计测试 {label}（{pattern}）"))
        if run_tests:
            issues.append(_run_tests(root, stack))
    else:
        issues.append(_warn("认不出栈（没有 pyproject.toml / package.json），跳过审计测试检查"))

    for i in issues:
        mark = {"ok": "✅", "warn": "⚠ ", "fail": "❌"}[i.level]
        print(f"  {mark} {i.text}")
    n_ok = sum(1 for i in issues if i.level == "ok")
    n_warn = sum(1 for i in issues if i.level == "warn")
    n_fail = sum(1 for i in issues if i.level == "fail")
    print(f"keel check {root.name}: {n_ok} 通过 · {n_fail} 失败 · {n_warn} 提醒")
    return 1 if n_fail else 0
