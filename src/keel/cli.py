"""入口：解析参数 → 分发 → 退出码。0 正常 / 1 有问题 / 2 用法错误。"""

from __future__ import annotations

import argparse
import platform
import sys
from pathlib import Path

from . import __version__
from .check import check
from .install import install
from .new import new, template_root

STACKS = ("python", "ts")
PROG = "keel"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="keel",
        description="新项目脚手架：模板复制 + 占位符替换（new）、agent 协作仓审计（check）、暴露 skill（install）。",
    )
    p.add_argument("--version", action="version", version=f"keel {__version__}")
    sub = p.add_subparsers(dest="cmd", metavar="CMD", required=True)

    sp = sub.add_parser("new", help="在 <dir>/<名> 生成骨架：common + 指定栈的模板，替换占位符；已存在的文件不覆盖")
    sp.add_argument("name", help="项目名（小写字母 / 数字 / 连字符，也是命令名与 skill 前缀）")
    sp.add_argument("--stack", choices=STACKS, required=True, help="python（uv + pytest）或 ts（pnpm + tsx + vitest）")
    sp.add_argument("--dir", default=".", help="父目录（默认当前目录；兄弟仓平级用 --dir ..）")
    sp.add_argument("--description", default="", help="一句话描述（进 README / pyproject / package.json）")
    sp.add_argument("--domain", default="", help="核心域名（生成 <名>-<域> 的 skill 与契约骨架）；不给则叫 core")
    sp.add_argument("--scopes", default="", help="提交 scope 列表，逗号分隔；不给则用 域 + cli,docs,skills,hooks,deps,data")

    sp = sub.add_parser("check", help="审计一个仓：必带件、skill 索引 / frontmatter / 链接 / 孤儿、反引号路径、钩子、分支、审计测试")
    sp.add_argument("repo", nargs="?", default=".", help="仓路径（默认当前目录）")
    sp.add_argument("--tests", action="store_true", help="连项目自己的审计测试一起跑（vitest / pytest）")

    sub.add_parser("doctor", help="自检：模板目录、用户级 skill 软链、提交钩子")

    sp = sub.add_parser("install", help="把本仓的 keel skill 暴露到 ~/.agents/skills/keel（软链，单一来源）")
    sp.add_argument("--copy", action="store_true", help="改为复制（会有第二份，需手动同步）")
    sp.add_argument("--force", action="store_true", help="目标已存在且不是本仓时替换")

    return p


def command_paths(parser: argparse.ArgumentParser, prefix: tuple[str, ...] = ()) -> list[str]:
    """全部命令路径（如 ['new', 'check', 'install']），给审计测试用。"""
    paths: list[str] = []
    for action in parser._actions:  # noqa: SLF001
        if not isinstance(action, argparse._SubParsersAction):  # noqa: SLF001
            continue
        for name, subparser in action.choices.items():
            full = prefix + (name,)
            paths.append(" ".join(full))
            paths.extend(command_paths(subparser, full))
    return paths


def option_names(parser: argparse.ArgumentParser, prefix: str = "") -> set[str]:
    """全部命令的参数名集合，形式 '<命令> --flag'（含子命令）。"""
    out: set[str] = set()
    for action in parser._actions:  # noqa: SLF001
        if isinstance(action, argparse._SubParsersAction):  # noqa: SLF001
            for name, subparser in action.choices.items():
                out |= option_names(subparser, f"{prefix}{name} " if prefix else f"{name} ")
        else:
            for opt in action.option_strings:
                out.add(f"{prefix}{opt}")
    return out


def doctor() -> int:
    root = Path(__file__).resolve().parents[2]
    print(f"{PROG} {__version__} · Python {platform.python_version()} ({platform.machine()})")
    ok = True
    for stack in ("common", *STACKS):
        d = template_root() / stack
        good = d.is_dir() and any(d.rglob("*"))
        ok &= good
        print(f"   {'✅' if good else '❌'} 模板 templates/{stack}（{sum(1 for f in d.rglob('*') if f.is_file()) if good else 0} 个文件）")
    link = Path.home() / ".agents" / "skills" / "keel"
    src = root / ".agents" / "skills" / "keel"
    if link.is_symlink() and link.resolve() == src.resolve():
        print("   ✅ 用户级 skill 软链已建（~/.agents/skills/keel）")
    else:
        print(f"   ⚠ 用户级 skill 未暴露（{link} 不指向本仓）；./keel install")
    if (root / ".git").exists():
        import subprocess

        cur = subprocess.run(["git", "config", "core.hooksPath"], cwd=root, capture_output=True, text=True).stdout.strip()
        print("   ✅ 提交钩子已挂（.githooks）" if cur == ".githooks" else f"   ⚠ core.hooksPath={cur or '(未设)'}；python3 scripts/setup_hooks.py")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "doctor":
        return doctor()
    if args.cmd == "new":
        try:
            return new(
                args.name,
                stack=args.stack,
                dir_=args.dir,
                description=args.description,
                domain=args.domain,
                scopes=args.scopes,
            )
        except ValueError as e:
            print(f"✗ {e}", file=sys.stderr)
            return 2
    if args.cmd == "check":
        return check(args.repo, run_tests=args.tests)
    if args.cmd == "install":
        return install(copy=args.copy, force=args.force)
    return 2


if __name__ == "__main__":
    sys.exit(main())
