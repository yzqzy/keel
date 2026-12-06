import fs from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { allKnownFlags, commandNames } from '../../src/cli/commands.js';
import { REPO_ROOT } from '../../src/config/env.js';

/**
 * 文档 ⇄ CLI 一致性：AGENTS / README / .agents / docs 里反引号内写的 `pnpm {{project}} …` / `./{{project}} …`
 * 命令必须存在、`--flag` 必须在册。教训：文档说支持、CLI 静默忽略，读文档的人拿到的是错的。
 */
const PROG = '{{project}}';
const DOC_GLOBS = ['.agents', 'AGENTS.md', 'README.md', 'docs'];
const CMD_RE = new RegExp('`[^`\\n]*?(?:(?:pnpm|uv run) |\\./)?\\b' + PROG + ' ((?:--[a-z-]+ )?[a-z][a-z-]*(?: [a-z][a-z-]+)?)([^`\\n]*)`', 'g');
const PLACEHOLDER = /[A-Z<>{}]/;

function collectDocs(): Array<{ file: string; text: string }> {
  const out: Array<{ file: string; text: string }> = [];
  const walk = (rel: string): void => {
    const abs = path.join(REPO_ROOT, rel);
    if (!fs.existsSync(abs)) return;
    if (fs.statSync(abs).isDirectory()) {
      for (const child of fs.readdirSync(abs)) walk(path.join(rel, child));
      return;
    }
    if (!rel.endsWith('.md') && !rel.endsWith('.mdc')) return;
    out.push({ file: rel, text: fs.readFileSync(abs, 'utf8') });
  };
  for (const rel of DOC_GLOBS) walk(rel);
  return out;
}

describe('文档里的命令都能在 CLI 里找到', () => {
  const docs = collectDocs();
  const names = commandNames();
  const flags = allKnownFlags();

  it('扫描到了文档（防空跑）', () => {
    expect(docs.length).toBeGreaterThanOrEqual(3);
  });

  it('命令存在', () => {
    const bad: string[] = [];
    let checked = 0;
    for (const { file, text } of docs) {
      for (const m of text.matchAll(CMD_RE)) {
        const cmd = m[1]!.trim();
        if (PLACEHOLDER.test(cmd) || cmd.startsWith('--')) continue;
        if (!names.has(cmd)) bad.push(`${file}: ${PROG} ${cmd}`);
        checked++;
      }
    }
    expect(bad, bad.join('\n')).toEqual([]);
    expect(checked).toBeGreaterThanOrEqual(2);
  });

  it('文档里出现的 flag 都在册', () => {
    const bad: string[] = [];
    for (const { file, text } of docs) {
      for (const m of text.matchAll(CMD_RE)) {
        const cmd = m[1]!.trim();
        for (const flag of m[2]?.match(/--[a-z][a-z-]*/g) ?? []) {
          if (!flags.has(flag)) bad.push(`${file}: ${PROG} ${cmd} ${flag}`);
        }
      }
    }
    expect([...new Set(bad)], [...new Set(bad)].join('\n')).toEqual([]);
  });
});
