# 0002 skill 暴露：仓内为源，~/.agents/skills/keel 软链

日期：2026-12-06 · 状态：已采纳

## 决策

- keel 的主 skill 只有一份：仓内 `.agents/skills/keel/`。用户级 `~/.agents/skills/keel` 是指向它的**软链**，由 `./keel install` 创建；`--copy` 只是备选（会有第二份，需手动同步）。

## 为什么

- pi 1.7.0 的 `dist/core/skills.js` 对 skill 目录里的软链显式 `statSync` 跟随（171–176 行），软链能被发现；已核实。
- 复制会立刻产生「仓里一份、用户级一份」的漂移，正是各仓 `.agents/README` 里禁止的「第二份拷贝」。

## 影响

- 在 keel 仓里工作时，项目级与用户级同名，pi 会报一次 name collision 警告并保留先发现的那份——无害，内容一样。
- 装完要用户开下一个 pi 会话确认 skills 列表里出现 keel（本会话不热加载）。
- 换机器：clone keel → `./keel install` 两步。
