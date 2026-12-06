import { describe, expect, it } from 'vitest';
import { SCOPES, validateCommitMessage } from '../../src/git/commit-message.js';
import { displayWidth } from '../../src/cli/format.js';

describe('提交信息规则', () => {
  it('接受合法首行', () => {
    expect(validateCommitMessage(`feat(${SCOPES[0]}): 中文摘要不超过宽度`)).toEqual([]);
    expect(validateCommitMessage('fix: 没有 scope 的跨全域提交\n\n- 正文讲为什么')).toEqual([]);
    expect(validateCommitMessage("Merge branch 'x'")).toEqual([]);
    expect(validateCommitMessage('feat: 带尾注\n\nCo-Authored-By: pi <a@b.c>')).toEqual([]);
  });

  it('拒绝坏格式与超宽', () => {
    expect(validateCommitMessage('更新了一下')[0]?.message).toContain('首行要写成');
    expect(validateCommitMessage('feat: ' + '很'.repeat(34))[0]?.message).toContain('显示宽度');
    expect(validateCommitMessage('feat(cli): 加了 doctor。').some((i) => i.message.includes('句号'))).toBe(true);
    expect(validateCommitMessage('feat(not-a-scope): 不在册').some((i) => i.message.includes('不在册'))).toBe(true);
    expect(validateCommitMessage('docs: 说明\n- 没空行').some((i) => i.message.includes('空一行'))).toBe(true);
    expect(validateCommitMessage('docs: 说明\n\nCo-Authored-By: 没有 email').some((i) => i.message.includes('Co-Authored-By'))).toBe(true);
  });

  it('显示宽度：中文算 2 列', () => {
    expect(displayWidth('ab中文')).toBe(6);
  });
});
