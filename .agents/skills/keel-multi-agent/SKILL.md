---
name: keel-multi-agent
description: >-
  本仓的多 agent 协作：哪些线值得派、写边界在哪、验收怎么收。用户说「多 agents 处理」「派活」「派 worker」「独立审查」时使用。
  只写本仓自己的边界；工具用法走全局 herd / herdr 技能。
  不用于：提交（keel-commit）；单文件 / 单命令的小事（main 直做）。
---

# keel-multi-agent

## 任务

把大任务拆开让 worker / pane 并行做完，main 只留拆题、授权闸门、验收、汇总。规则在
[契约](../../contracts/keel-multi-agent.mdc)；本页只写本仓的边界与顺序。

## 口令 → 入口

| 用户说 | 做什么 | 入口 |
|---|---|---|
| 多 agents 处理 / 并行做 | 出计划表 → 派活 → 收尾 | 执行 1–4 |
| 派个 worker / 派活 | 任务书写清目标、输入、写边界、验收、怎么验证、什么情况停手 | 执行 2 |
| 独立审查 / 第二意见 | 交给另一个 provider 的 reviewer，审已稳定的文件 | 执行 2 |
| 收一下 / 验收 | collect → 对照 owns= → accept → close | 执行 3 |

## 输入与默认值

- 先 `herd models` 看可用 worker 与容量，别按印象挑名字；写任务必带 `owns=`，不给 `owns=` 就是报告-only。
- 派活前 `herd run list` 确认 run 是本项目的；本项目没有指针就 `herd run create name=…`，不要去 use 别的项目的 run。
- worker 分工：模板 / 命令改动给 coder；「参考仓有哪些新通用件」给 research；独立审查给 reviewer（ preferably 另一 provider）。
- 能并行的不要串 `after=`；只有「实现依赖调研 / 审查依赖实现」才串，且 `after=` 等的是 main 验收。
- 每条线先答一句：**「这条线的结果会改变 main 的哪个决定？」** 答不出 → 不派。
- 线级预算：检查项每线 ≤ 6；探查 ≤ 3 次批量读取；到点就出结论，不临时加项。

## 本仓写边界

| 目录 / 文件 | 谁能写 | 说明 |
|---|---|---|
| `templates/python/`、`templates/ts/` | 带 `owns=` 的 coder，一条线一个栈目录 | 改完必须各自生成演示项目跑闸；common 改动两条线都要验 |
| `src/keel/` | 带 `owns=` 的 coder | `check.py` 与 `new.py` 分开派，避免并行改同一文件 |
| `.agents/`、`docs/` | main（或 docs 类 worker，需 `owns=`） | 规则文案，改了要 `./keel check .` |
| `AGENTS.md`、`contracts/`、`~/workspace/README.md` 登记 | **只能 main** | 用户确认类动作 |
| `~/.agents/skills/keel` 软链 | 只能 main | `./keel install`，装完要用户下个会话确认 |

## 执行（按序）

1. **计划表**：线 / 执行者 / 产物（`output=` 绝对路径）/ 改变 main 哪个决定。座位多也不硬拆线。
2. **任务书 + spawn**：目标、输入、写边界（`owns=`）、验收标准、怎么验证、什么情况停手；异步必带 `output=`。任务书写长不是问题，别因长而放弃派发。
3. **验收**：`herd collect jobId=…` 读产物 → 对照 `owns=` 核对真实改动 → `herd accept`。`completed` ≠ 验收；产物 0 字节或报错就别 accept；job 仍 running 先等。
4. **收尾**：**先 `herd close jobId=…` 释放容量 → 再 `herdr stop` / `tab_close` 收 pane**。向用户说明每个 worker 做了什么、关键结果、遗留项。

## 必须遵守

- 授权闸门只在 main；worker 不代劳、不顺手做。
- 未经用户明确要求，任何 agent 都不 commit / push。
- 不把客户信息 / PII / 凭据派给云 worker（`private.enabled=false` 时），任务文本里也不带。
- 派出去之后不许干什么 → 全在契约，本页不重复。
