import { displayWidth } from '../cli/format.js';

/**
 * 提交信息校验（纯函数，`commit-msg` 钩子与测试共用）。
 *
 * 口径与 `.agents/skills/{{project}}-commit` 一致：首行 `type(scope): 中文摘要`，**按显示宽度**限长
 * （中文 2 列、ASCII 1 列），body 讲为什么、行宽放宽到 120。只校验格式，不猜内容好坏；
 * merge / revert / fixup 等自动生成的首行放行。scope 在册：{{scopes}}。
 */

export const COMMIT_TYPES = ['feat', 'fix', 'perf', 'refactor', 'style', 'docs', 'test', 'chore'] as const;
export type CommitType = (typeof COMMIT_TYPES)[number];

/** 在册 scope（改这里要同步 .agents/skills/{{project}}-commit/SKILL.md） */
export const SCOPES: readonly string[] = ['{{scopes}}'].flatMap((s) => s.split(',')).filter(Boolean);

export const HEADER_MAX_WIDTH = 72;
export const BODY_MAX_WIDTH = 120;

const HEADER_RE = new RegExp(
  `^(?<type>${COMMIT_TYPES.join('|')})(?:\\((?<scope>[a-z0-9][a-z0-9/,-]*)\\))?!?: (?<subject>.+)$`,
);
/** git 自动生成或 rebase 辅助的首行：不校验 */
const EXEMPT_RE = /^(Merge |Revert |fixup! |squash! |amend! |Reapply )/;
const CO_AUTHOR_RE = /^Co-Authored-By: [^<>]+ <[^<>\s]+>$/;

export type CommitMessageIssue = { line: number; message: string };

/** 去掉 git 自动加的 `#` 注释行后，剩余行（保留原行号） */
function contentLines(lines: string[]): Array<{ line: number; text: string }> {
  return lines
    .map((text, i) => ({ line: i + 1, text }))
    .filter(({ text }) => !text.startsWith('#'));
}

/**
 * 校验整段提交信息，返回全部问题（空数组 = 通过）。
 * 1. 首行必须 `type(scope): subject`，type 在白名单，scope 只许小写字母 / 数字 与 `/ , -` 且在册；`!` 表示 BREAKING；
 * 2. 首行显示宽度 ≤ 72；摘要末尾不加句号；
 * 3. 有 body 时首行后必须空一行；body / 尾注每行显示宽度 ≤ 120；
 * 4. `Co-Authored-By` 若出现必须是 `名字 <email>` 形状。
 */
export function validateCommitMessage(text: string): CommitMessageIssue[] {
  const content = contentLines(text.replace(/\r\n/g, '\n').split('\n'));
  const issues: CommitMessageIssue[] = [];

  const header = content.find(({ text: t }) => t.trim() !== '');
  if (!header) return [{ line: 1, message: '提交信息为空' }];
  if (EXEMPT_RE.test(header.text)) return [];

  const m = HEADER_RE.exec(header.text);
  if (!m?.groups) {
    return [
      {
        line: header.line,
        message: `首行要写成 type(scope): 中文摘要——type ∈ {${COMMIT_TYPES.join(', ')}}，scope 只许小写字母/数字与 / , - 且在册（跨全域可省略）`,
      },
    ];
  }
  const { scope, subject } = m.groups as { scope?: string; subject: string };
  const headerWidth = displayWidth(header.text);
  if (headerWidth > HEADER_MAX_WIDTH) {
    issues.push({ line: header.line, message: `首行显示宽度 ${headerWidth} 列 > ${HEADER_MAX_WIDTH}（中文算 2 列）：把补充说明挪到 body，摘要只留一句` });
  }
  if (/[.。]$/.test(subject)) issues.push({ line: header.line, message: '摘要末尾不加句号' });
  for (const s of (scope ?? '').split(',')) {
    if (s && !SCOPES.includes(s)) issues.push({ line: header.line, message: `scope ${s} 不在册：${SCOPES.join(' / ')}（跨全域可省略）` });
  }

  const rest = content.filter(({ line }) => line > header.line);
  const firstBody = rest.find(({ text: t }) => t.trim() !== '');
  if (firstBody) {
    const between = rest.filter(({ line }) => line > header.line && line < firstBody.line);
    if (between.length === 0) issues.push({ line: header.line, message: '首行与 body 之间要空一行' });
  }
  for (const { line, text: t } of rest) {
    if (t.trim() === '') continue;
    const width = displayWidth(t);
    if (width > BODY_MAX_WIDTH) issues.push({ line, message: `这一行显示宽度 ${width} 列 > ${BODY_MAX_WIDTH}：换行拆开` });
    if (t.startsWith('Co-Authored-By: ') && !CO_AUTHOR_RE.test(t)) issues.push({ line, message: 'Co-Authored-By 要写成「名字 <email>」' });
  }
  return issues;
}

/** 给钩子打印用：一行一个问题 + 顶部一句怎么改 */
export function formatIssues(issues: readonly CommitMessageIssue[]): string {
  const head = `❌ 提交信息不符合 .agents/skills/{{project}}-commit（改 message，不要 --no-verify）：`;
  return [head, ...issues.map(({ line, message }) => `   L${line}: ${message}`)].join('\n');
}
