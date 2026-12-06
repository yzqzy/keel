import fs from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { REPO_ROOT } from '../../src/config/env.js';

/**
 * Skill 资产审计（盯索引覆盖与文档腐烂）。对 `.agents/**` 做四件事：
 *  ① `.agents/skills/<name>/SKILL.md` 每个都登记在 `.agents/README.md`；
 *  ② `.agents` 下所有 Markdown 的相对链接目标存在；
 *  ③ frontmatter `name` = 目录名、`description` 非空；
 *  ④ skill 目录下 `references/*.md` 没有孤儿。
 */
const AGENTS_DIR = path.join(REPO_ROOT, '.agents');

function walkMd(rel: string, out: string[] = []): string[] {
  const abs = path.join(AGENTS_DIR, rel);
  for (const child of fs.readdirSync(abs)) {
    const relChild = path.join(rel, child);
    if (fs.statSync(path.join(AGENTS_DIR, relChild)).isDirectory()) walkMd(relChild, out);
    else if (relChild.endsWith('.md')) out.push(relChild);
  }
  return out;
}

const skillDirs = fs.existsSync(path.join(AGENTS_DIR, 'skills'))
  ? fs.readdirSync(path.join(AGENTS_DIR, 'skills')).filter((d) => fs.existsSync(path.join(AGENTS_DIR, 'skills', d, 'SKILL.md')))
  : [];

function linkTargets(rel: string): string[] {
  const text = fs.readFileSync(path.join(AGENTS_DIR, rel), 'utf8');
  const out: string[] = [];
  for (const m of text.matchAll(/(?<!\[)\]\(([^)#\s]+)(?:#[^)]*)?\)/g)) {
    const t = m[1]!;
    if (/^(https?:|mailto:)/.test(t)) continue;
    out.push(t.startsWith('/') ? path.relative(AGENTS_DIR, t) : path.normalize(path.join(path.dirname(rel), t)));
  }
  return out;
}

describe('.agents 技能资产审计', () => {
  const agentsMd = walkMd('');
  const readme = fs.readFileSync(path.join(AGENTS_DIR, 'README.md'), 'utf8');

  it('至少有一个 skill', () => {
    expect(skillDirs.length).toBeGreaterThan(0);
  });

  it('每个 skill 都登记在 .agents/README.md（索引覆盖）', () => {
    const missing = skillDirs.filter((d) => !readme.includes(`skills/${d}/SKILL.md`));
    expect(missing, '.agents/README.md 技能索引 / 按口令表缺项').toEqual([]);
  });

  it('.agents 内相对链接都指向存在的文件（文档腐烂）', () => {
    const broken = agentsMd.flatMap((rel) => linkTargets(rel).filter((t) => !fs.existsSync(path.join(AGENTS_DIR, t))).map((t) => `${rel} → ${t}`));
    expect(broken).toEqual([]);
  });

  it('frontmatter：name = 目录名，description 非空', () => {
    const problems: string[] = [];
    for (const d of skillDirs) {
      const text = fs.readFileSync(path.join(AGENTS_DIR, 'skills', d, 'SKILL.md'), 'utf8');
      const fm = /^---\n([\s\S]*?)\n---/.exec(text);
      if (!fm) {
        problems.push(`${d}: 无 frontmatter`);
        continue;
      }
      const name = /^name:\s*(\S+)\s*$/m.exec(fm[1]!)?.[1];
      if (name !== d) problems.push(`${d}: name=${name ?? '(缺)'}`);
      if (!/^description:/m.test(fm[1]!)) problems.push(`${d}: 缺 description`);
    }
    expect(problems).toEqual([]);
  });

  it('references/ 无孤儿文件', () => {
    const orphans: string[] = [];
    for (const d of skillDirs) {
      const refDir = path.join(AGENTS_DIR, 'skills', d, 'references');
      if (!fs.existsSync(refDir)) continue;
      const files = fs.readdirSync(refDir).filter((f) => f.endsWith('.md'));
      const corpus = [fs.readFileSync(path.join(AGENTS_DIR, 'skills', d, 'SKILL.md'), 'utf8'), ...files.map((f) => fs.readFileSync(path.join(refDir, f), 'utf8'))].join('\n');
      for (const f of files) if (!corpus.includes(f)) orphans.push(`skills/${d}/references/${f}`);
    }
    expect(orphans, 'references 里没人引用的文件：并入其它文件、从 SKILL.md 链接，或删').toEqual([]);
  });
});
