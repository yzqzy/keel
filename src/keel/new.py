"""keel new：复制 templates/common + templates/<stack>，替换占位符与文件名；已存在的文件跳过（不覆盖）。

只做机械活，不做任何判断：事实源、红线、域 skill 内容由 agent 按 keel skill 的 SOP 起草。
"""

from __future__ import annotations

import re
import stat
from pathlib import Path

NAME_RE = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
DEFAULT_SCOPES = "cli,docs,skills,hooks,deps,data"
EXECUTABLES = ("{{project}}", ".githooks/commit-msg")
STACK_VALUES = {
    "python": {
        "{{runtime}}": "Python 3.12 + uv",
        "{{run_cmd}}": "uv run {project}",
        "{{catalog_path}}": "src/{package}/commands.py",
        "{{check_cmd}}": "uv sync --extra dev && uv run pytest",
        "{{hooks_cmd}}": "python3 scripts/setup_hooks.py",
        "{{hook_script}}": "scripts/commit_msg_hook.py",
        "{{rule_module}}": "src/{package}/git/commit_message.py",
        "{{version_cmd}}": "uv --version",
        "{{install_check}}": "`uv sync --extra dev` 无报错，`.venv/` 出现",
    },
    "ts": {
        "{{runtime}}": "Node ≥ 20 + pnpm",
        "{{run_cmd}}": "pnpm {project}",
        "{{catalog_path}}": "src/cli/commands.ts",
        "{{check_cmd}}": "pnpm install && pnpm check",
        "{{hooks_cmd}}": "node scripts/setup-hooks.mjs",
        "{{hook_script}}": "scripts/commit-msg-hook.ts",
        "{{rule_module}}": "src/git/commit-message.ts",
        "{{version_cmd}}": "node --version && pnpm --version",
        "{{install_check}}": "`pnpm install` 无报错，`node_modules/` 出现",
    },
}


def template_root() -> Path:
    return Path(__file__).resolve().parents[2] / "templates"


def new(
    name: str,
    stack: str,
    dir_: str = ".",
    description: str = "",
    domain: str = "",
    scopes: str = "",
) -> int:
    if not NAME_RE.match(name):
        raise ValueError(f"项目名只能是小写字母 / 数字 / 连字符，且以字母开头：{name!r}")
    domain = domain or "core"
    if not NAME_RE.match(domain):
        raise ValueError(f"域名格式同项目名：{domain!r}")
    scopes = scopes or f"{domain},{DEFAULT_SCOPES}"
    values = {
        "{{project}}": name,
        "{{description}}": description or f"{name}（待补一句话描述）",
        "{{domain}}": domain,
        "{{scopes}}": scopes,
        "{{package}}": name.replace("-", "_") if stack == "python" else name,
    }
    values.update({k: v.format(project=name, package=values["{{package}}"]) for k, v in STACK_VALUES[stack].items()})
    target = Path(dir_).expanduser().resolve() / name
    created: list[Path] = []
    skipped: list[Path] = []

    for src_root in (template_root() / "common", template_root() / stack):
        if not src_root.is_dir():
            raise ValueError(f"模板目录不存在：{src_root}")
        for src in sorted(src_root.rglob("*")):
            if not src.is_file():
                continue
            rel_raw = src.relative_to(src_root).as_posix()
            rel = rel_raw
            for k, v in values.items():
                rel = rel.replace(k, v)
            dst = target / rel
            if dst.exists():
                skipped.append(dst)
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            text = src.read_text(encoding="utf-8")
            for k, v in values.items():
                text = text.replace(k, v)
            dst.write_text(text, encoding="utf-8")
            if rel_raw in EXECUTABLES:
                dst.chmod(dst.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
            created.append(dst)

    rel_target = target.relative_to(Path.cwd()) if target.is_relative_to(Path.cwd()) else target
    print(f"keel new → {rel_target}  （栈 {stack}，{len(created)} 个文件，{len(skipped)} 个已存在跳过）")
    for p in created:
        print(f"   + {p.relative_to(target)}")
    for p in skipped:
        print(f"   = 已存在，未动：{p.relative_to(target)}")
    print("下一步（判断件，agent 按 keel skill 起草）：")
    print("   1. AGENTS.md：项目形态 / 事实源 / 最高频命令 / 红线 / 自验")
    print(f"   2. .agents/skills/{name}-{domain}/SKILL.md 与 contracts/{name}-{domain}-contract.mdc")
    print("   3. docs/soft-rules.md（默认 / 必须问 / 红线）、docs/adr/0001-init.md")
    print(f"   4. 装依赖跑闸 → keel check {rel_target} → git init（main）→ 首提分笔 → 推送须点名")
    return 0
