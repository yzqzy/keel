/**
 * git `commit-msg` 钩子入口（由 .githooks/commit-msg 调用，参数是临时 message 文件）。
 * 规则本体在 src/git/commit-message.ts；不通过退出 1，git 会保留 message 让你改。
 */
import fs from 'node:fs';
import { formatIssues, validateCommitMessage } from '../src/git/commit-message.js';

const file = process.argv[2];
if (!file) {
  console.error('用法：tsx scripts/commit-msg-hook.ts <COMMIT_EDITMSG 文件>');
  process.exit(2);
}
const issues = validateCommitMessage(fs.readFileSync(file, 'utf8'));
if (issues.length > 0) {
  console.error(formatIssues(issues));
  process.exit(1);
}
