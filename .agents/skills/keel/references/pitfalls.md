# 踩过的坑（2026-12-06 起）

- **分支**：`git init` 默认可能是 master；`git branch -M main` 再推。
- **首提**：GitHub 引导的 `first commit` 会撞本仓钩子（英文、无 type）；首提按 keel-commit 分笔。
- **pi 不读 .mdc**：`.agents/contracts/*.mdc` 是 Cursor 格式；pi 只读 AGENTS.md 与 `.agents/skills/*/SKILL.md`。所以「未授权不提交」这类 always-on 红线必须同时写在 AGENTS.md。
- **钩子不会自己挂**：Python 栈要跑 `python3 scripts/setup_hooks.py`；TS 栈 `postinstall` 自动挂，但已指向别处的克隆不动。
- **skill 暴露**：`~/.agents/skills/` 是 pi 的用户级发现路径；pi 1.7.0 的 `skills.js` 对软链显式 `statSync` 跟随，所以 `keel install` 用软链，仓内 `.agents/skills/keel/` 是唯一来源。在 keel 仓里工作时，项目级与用户级同名会被 pi 报一次「name collision」警告，无害。
- **文档命令审计的正则**：`\b` 要放在项目名前，不是放在可选前缀 `./` 前，否则 `./<名> doctor` 永远匹配不上；代码块（三反引号）里的命令不算，只有行内反引号算。
- **uv run 回落到全局**：没 `uv sync --extra dev` 时，`uv run pytest` 可能用到 PATH 里的全局 pytest（anaconda 3.13），报找不到包。
- **可执行位**：模板文件名本身含占位符（`{{project}}`），比对要用替换前的名字，否则 `chmod +x` 漏掉入口脚本。
- **预览会骗人**：缩略图上的 JPEG 伪影看着像水印（lynn 案例）；下结论前把灰度拉伸显形。
- **同图不同资源名**：PDF 里同一张图在不同页资源名可能不同（Im2 / Im3）；按对象 + 位置聚合，不按名字。
