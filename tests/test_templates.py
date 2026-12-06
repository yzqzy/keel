"""模板与 keel 同源核对：Python 模板的提交规则要和 keel 自己的行为一致；模板里不许出现 new() 不认识的占位符。"""

from __future__ import annotations

import re
import types
from pathlib import Path

from keel.git.commit_message import SCOPES, display_width, validate
from keel.new import STACK_VALUES

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
BASE_KEYS = {"project", "package", "description", "domain", "scopes"}
S = SCOPES[0]
SAMPLES = [
    f"feat({S}): 中文摘要不超过宽度",
    "更新了一下",
    f"feat({S}): " + "很" * 34,
    f"feat({S}): 加了 doctor。",
    "feat(not-a-scope): 不在册",
    "docs: 说明\n- 没空行",
    "docs: 说明\n\n" + "x" * 130,
    "docs: 说明\n\nCo-Authored-By: 没有 email",
    "Merge branch 'x'",
    "feat: 带尾注\n\nCo-Authored-By: pi <a@b.c>",
]


def _load_python_template_module():
    src = (TEMPLATES / "python/src/{{package}}/git/commit_message.py").read_text(encoding="utf-8")
    src = src.replace("{{scopes}}", ",".join(SCOPES))  # 同一张 scope 表，行为才可比
    mod = types.ModuleType("tpl_commit_message")
    exec(compile(src, "commit_message.py", "exec"), mod.__dict__)  # noqa: S102
    return mod


def test_python_template_rules_match_keel():
    mod = _load_python_template_module()
    for s in SAMPLES:
        assert mod.validate(s) == validate(s), s
    assert mod.display_width("ab中文") == display_width("ab中文") == 6


def test_every_placeholder_is_known_to_new():
    known = {k.strip("{}") for k in STACK_VALUES["python"]} | BASE_KEYS
    unknown: list[str] = []
    for f in TEMPLATES.rglob("*"):
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        for tok in re.findall(r"\{\{([a-z_]+)\}\}", text):
            if tok not in known:
                unknown.append(f"{f.relative_to(TEMPLATES)}: {{{{{tok}}}}}")
    assert unknown == [], f"模板里有 keel new 不认识的占位符：{unknown}"


def test_both_stacks_expose_same_stack_placeholders():
    assert set(STACK_VALUES["python"]) == set(STACK_VALUES["ts"])


def test_executables_marked_in_template_tree():
    for stack in ("python", "ts"):
        assert (TEMPLATES / stack / "{{project}}").exists()
        assert (TEMPLATES / stack / ".githooks" / "commit-msg").exists()
