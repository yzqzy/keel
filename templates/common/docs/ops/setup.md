# 新机器初始化

## 有序步骤

| 步 | 命令 | 验收 |
| --- | --- | --- |
| 1 | 装运行时：【待填】（Python 栈：uv；TS 栈：Node ≥ 20 + pnpm） | `{{version_cmd}}` 有输出 |
| 2 | 进仓装依赖 | {{install_check}} |
| 3 | `./{{project}} doctor` | 自检通过 |
| 4 | `{{hooks_cmd}}`（启用 commit-msg 校验） | 打印 `core.hooksPath → .githooks` |
| 5 | 【待填】端到端一条命令 | 【待填】预期输出 |

## 常见报错

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 【待填】 | 【待填】 | 【待填】 |

## 入口两种，等价

`./{{project}} <cmd>`（仓内可执行，直跑 src）与 `{{run_cmd}}`。想裸敲 `{{project}}`：【待填 软链或全局安装方式】。
