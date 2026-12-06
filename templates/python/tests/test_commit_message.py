from {{package}}.git.commit_message import SCOPES, display_width, validate


def test_accepts_valid_messages():
    assert validate(f"feat({SCOPES[0]}): 中文摘要不超过宽度") == []
    assert validate("fix: 没有.scope 的跨全域提交\n\n- 正文讲为什么") == []
    assert validate("Merge branch 'x'") == []
    assert validate("feat: 带尾注\n\nCo-Authored-By: pi <a@b.c>") == []


def test_rejects_bad_format_and_width():
    assert validate("更新了一下")[0].startswith("首行格式")
    assert validate("feat: " + "很" * 34)[0].startswith("首行显示宽度")
    assert any("句号" in e for e in validate("feat(cli): 加了 doctor。"))
    assert any("scope" in e for e in validate("feat(not-a-scope): 不在册"))
    assert any("空一行" in e for e in validate("docs: 说明\n- 没空行"))
    assert any("120" in e for e in validate("docs: 说明\n\n" + "x" * 130))
    assert any("Co-Authored-By" in e for e in validate("docs: 说明\n\nCo-Authored-By: 没有 email"))


def test_display_width_counts_cjk_as_two():
    assert display_width("ab中文") == 6
