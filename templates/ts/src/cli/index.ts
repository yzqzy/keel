/** {{project}} 入口：解析参数 → 分发 → 打印 → 退出码。0 正常 / 1 有失败 / 2 用法错误。 */
import { execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { COMMANDS, helpText } from './commands.js';

const PROG = '{{project}}';
/** 仓根：本文件在 src/cli/ 下，向上两级 */
const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');

function doctor(): number {
  console.log(`${PROG} · Node ${process.version} (${process.arch})`);
  if (fs.existsSync(path.join(REPO_ROOT, '.git'))) {
    let current = '';
    try {
      current = execSync('git config core.hooksPath', { cwd: REPO_ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
    } catch {
      current = ''; // 未设置时 git config 退出码 1
    }
    console.log(current === '.githooks' ? '   ✅ 提交钩子已挂（.githooks）' : `   ⚠ core.hooksPath=${current || '(未设)'}；启用：node scripts/setup-hooks.mjs`);
  }
  // 【待填】依赖导入检查、外部工具探测
  return 0;
}

export function main(argv: string[] = process.argv.slice(2)): number {
  const [cmd] = argv;
  if (!cmd) {
    console.log(helpText(PROG));
    return 2;
  }
  if (cmd === '--help' || cmd === '-h') {
    console.log(helpText(PROG));
    return 0;
  }
  if (!COMMANDS.some((c) => c.name === cmd)) {
    console.error(`未知命令：${cmd}\n${helpText(PROG)}`);
    return 2;
  }
  if (cmd === 'doctor') return doctor();
  // 【待填】其它命令的分发：处理函数按域放 src/cli/commands/<域>.ts，这里只挂名字
  console.error(`${cmd}：还没实现（处理函数写到 src/cli/commands/<域>.ts，在 commands.ts 登记，在这里挂上）`);
  return 2;
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1]);
if (isMain) process.exit(main());
