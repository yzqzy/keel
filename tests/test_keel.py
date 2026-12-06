"""keel 自身：new（占位符、可执行位、不覆盖、连字符包名）与 check（新仓通过；坏链 / 索引漏项 / 反引号路径腐烂要抓到）。"""

from __future__ import annotations

import pytest

from keel.check import check
from keel.new import new


def _gen(tmp_path, name="demo", stack="python"):
    out = tmp_path / "out"
    out.mkdir()
    assert new(name, stack=stack, dir_=str(out), description="演示", domain="ingest") == 0
    return out / name


def test_new_replaces_placeholders_and_sets_exec_bits(tmp_path):
    p = _gen(tmp_path)
    files = [f for f in p.rglob("*") if f.is_file()]
    assert len(files) >= 25
    leftovers = [str(f) for f in files if "{{" in f.read_text(encoding="utf-8", errors="replace")]
    assert leftovers == []
    assert (p / "src" / "demo" / "cli.py").exists()
    assert (p / ".agents" / "skills" / "demo-commit" / "SKILL.md").exists()
    assert (p / ".agents" / "contracts" / "demo-ingest-contract.mdc").exists()
    assert (p / "demo").stat().st_mode & 0o111, "入口脚本要可执行"
    assert (p / ".githooks" / "commit-msg").stat().st_mode & 0o111, "钩子要可执行"
    assert "uv sync --extra dev && uv run pytest" in (p / "AGENTS.md").read_text()


def test_new_hyphen_name_uses_underscore_package(tmp_path):
    p = _gen(tmp_path, name="demo-py")
    assert (p / "src" / "demo_py" / "cli.py").exists()
    assert (p / "demo-py").exists()
    assert 'demo-py = "demo_py.cli:main"' in (p / "pyproject.toml").read_text()
    assert "from demo_py.commands import" in (p / "tests" / "test_cli_catalog.py").read_text()


def test_new_rejects_bad_name(tmp_path):
    with pytest.raises(ValueError, match="项目名"):
        new("Bad Name", stack="python", dir_=str(tmp_path))


def test_new_does_not_overwrite(tmp_path, capsys):
    p = _gen(tmp_path)
    (p / "AGENTS.md").write_text("# mine\n", encoding="utf-8")
    new("demo", stack="python", dir_=str(tmp_path / "out"), description="x")
    assert (p / "AGENTS.md").read_text() == "# mine\n"
    assert "已存在" in capsys.readouterr().out


def test_check_passes_on_fresh_project(tmp_path, capsys):
    p = _gen(tmp_path)
    assert check(str(p)) == 0
    out = capsys.readouterr().out
    assert "0 失败" in out and "认不出栈" not in out


def test_check_fails_on_broken_link_and_missing_index(tmp_path, capsys):
    p = _gen(tmp_path)
    idx = p / ".agents" / "README.md"
    idx.write_text(idx.read_text().replace("demo-commit/SKILL.md", " gone") + "\n[坏链](docs/nope.md)\n", encoding="utf-8")
    assert check(str(p)) == 1
    out = capsys.readouterr().out
    assert "索引漏了 demo-commit" in out and "docs/nope.md" in out


def test_check_catches_backtick_path_rot(tmp_path, capsys):
    p = _gen(tmp_path)
    ag = p / "AGENTS.md"
    ag.write_text(ag.read_text() + "\n见 `src/gone/thing.py`。\n", encoding="utf-8")
    assert check(str(p)) == 1
    assert "src/gone/thing.py" in capsys.readouterr().out


def test_check_warns_without_git(tmp_path, capsys):
    p = _gen(tmp_path)
    check(str(p))
    out = capsys.readouterr().out
    assert "core.hooksPath" not in out  # 没有 .git 时不该报钩子未挂
