/**
 * 命令目录：所有命令与参数只在这里登记；index.ts 只做分发与打印。
 * `pnpm {{project}} --help` 是事实源；tests/skills/docs-commands.test.ts 核对文档里写的命令与参数真实存在。
 */
export type Command = {
  name: string;
  summary: string;
  /** 该命令（含子命令）用到的全部长参数，文档里出现的 --xxx 都要能在这里找到 */
  flags: string[];
  /** 子命令名；没有就留空 */
  sub?: string[];
};

export const COMMANDS: Command[] = [
  { name: 'doctor', summary: '自检：Node 版本、提交钩子', flags: [] },
  // 新命令加在这里，例：
  // { name: '<域>', summary: '…', flags: ['--out', '--dry-run'], sub: ['run', 'check'] },
];

export function commandNames(): Set<string> {
  const out = new Set<string>();
  for (const c of COMMANDS) {
    out.add(c.name);
    for (const s of c.sub ?? []) out.add(`${c.name} ${s}`);
  }
  return out;
}

export function allKnownFlags(): Set<string> {
  return new Set(COMMANDS.flatMap((c) => c.flags));
}

export function helpText(prog: string): string {
  const lines = [`用法：${prog} <命令> [参数]`, '', '命令：'];
  for (const c of COMMANDS) {
    lines.push(`  ${c.name}${c.sub ? ` [${c.sub.join('|')}]` : ''}${' '.repeat(Math.max(2, 16 - c.name.length - (c.sub?.join('|').length ?? 0)))}${c.summary}`);
  }
  lines.push('', '完整参数看源码 src/cli/commands.ts（命令目录只有这一处）。');
  return lines.join('\n');
}
