"""命令目录：所有子命令与参数只在这里登记；cli.py 只做分发与打印。`{{project}} --help` 是事实源，
tests/test_cli_catalog.py 核对文档里写的命令与参数真实存在。
"""

from __future__ import annotations

import argparse

from . import __version__

PROG = "{{project}}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog=PROG, description="【待填】一句话")
    p.add_argument("--version", action="version", version=f"{PROG} {__version__}")
    sub = p.add_subparsers(dest="cmd", metavar="CMD", required=True)

    sub.add_parser("doctor", help="自检：Python 版本、提交钩子")

    # 新命令在这里登记（别在 cli.py 手写 help 字符串）：
    # sp = sub.add_parser("<域>", help="…")
    # sp.add_argument("inputs", nargs="+", help="…")
    # sp.add_argument("--flag", help="…")
    return p


def command_paths(parser: argparse.ArgumentParser, prefix: tuple[str, ...] = ()) -> list[str]:
    """全部命令路径（如 ['doctor', '<域> run']），给审计测试用。"""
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
