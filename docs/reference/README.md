# reference（外部参考）

**外部参考为主**：参考仓的哪些通用件值得同步进 keel 模板——不构成本仓规则。路径是本机兄弟仓，只登记不链接。

| 仓 | 文件 | 拿什么 | 已同步到 |
| --- | --- | --- | --- |
| `~/workspace/mdm` | `~/workspace/mdm/src/cli/skills-audit.test.ts`、`~/workspace/mdm/src/cli/docs-commands.test.ts` | skill 资产审计四件事；文档命令对账 | `templates/ts/tests/skills/*`（泛化为按 `COMMANDS` 表对账） |
| `~/workspace/mdm` | `~/workspace/mdm/src/git/commit-message.ts`、`~/workspace/mdm/scripts/setup-hooks.mjs`、`~/workspace/mdm/.githooks/commit-msg` | 显示宽度限长、分笔口径、钩子挂载 | `templates/ts/src/git/commit-message.ts` 等 |
| `~/workspace/mdm` | `~/workspace/mdm/AGENTS.md`、`~/workspace/mdm/.agents/README.md`、`~/workspace/mdm/docs/README.md` | L0–L3 阅读路径、按口令找 skill、docs 四分类 | `templates/common/*` |
| `~/workspace/hp-research` | `~/workspace/hp-research/.agents/contracts/hp-multi-agent-contract.mdc`、`hp-commit.mdc`、`plain-chinese.mdc` | 派活红线（项目层）、提交须授权（alwaysApply）、白话 | `templates/common/.agents/contracts/*` |
| `~/workspace/hp-research` | `~/workspace/hp-research/docs/soft-rules.md` | 「默认 / 必须问 / 红线」三列表 | `templates/common/docs/soft-rules.md` |
| `~/workspace/lynn` | `~/workspace/lynn/src/lynn/git/commit_message.py`、`~/workspace/lynn/scripts/commit_msg_hook.py`、`~/workspace/lynn/tests/test_skills_audit.py` | 同一套规范落到 Python / uv | `templates/python/*` |

同步方式：字节抄再泛化（去掉业务、留口径），不抄结构。参考仓改了通用件 → 回头同步模板 → 两套栈各生成演示项目跑闸。
