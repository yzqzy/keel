// pnpm install 后把 git 钩子目录指到仓内 .githooks（版本可控）；非 git 仓 / 已指向别处的克隆不动
import { execSync } from 'node:child_process';
import fs from 'node:fs';

if (!fs.existsSync('.git')) {
  console.log('hooks: 非 git 仓，跳过');
  process.exit(0);
}
let current = '';
try {
  current = execSync('git config core.hooksPath', { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
} catch {
  current = ''; // 未设置时 git config 退出码 1
}
if (current === '.githooks') process.exit(0);
if (current && current !== '.githooks') {
  console.log(`hooks: core.hooksPath 已指向 ${current}，不覆盖（要启用仓内钩子：git config core.hooksPath .githooks）`);
  process.exit(0);
}
execSync('git config core.hooksPath .githooks');
console.log('hooks: core.hooksPath → .githooks（commit-msg 校验已启用）');
