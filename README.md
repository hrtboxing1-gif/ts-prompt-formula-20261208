# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/hrtboxing1-gif/ts-prompt-formula-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/hrtboxing1-gif/ts-prompt-formula-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

An entry for the make.fun bounty "One-Shot TypeScript Prompt Formula" ($2, free entry).
The brief: a reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in one pass. The sealed
gate allows 1–1000 characters.

## The formula

```
# 角色：Senior TypeScript Staff Engineer
## 硬约束：
1. 启用strict模式，禁止any/@ts-ignore/escape hatch
2. 所有外部输入用zod全量校验
3. 所有异常显式捕获处理，无静默失败
4. 核心逻辑单元测试覆盖率100%
5. npm run build + lint 零错误零警告才可交付
## 自验要求：
1. 先跑全量测试，附测试通过日志
2. 模拟3次边界场景调用，输出运行结果
3. 附100字内架构说明，所有函数加JSDoc注释
## 参数占位符：{APP_NAME} {FEATURES} {STACK} {ENV_REQS} {BUSINESS_RULES}
```

323 characters. Why this shape wins a staff engineer's trust: the role
sets the bar (senior staff engineer, not "helpful assistant"); the hard
constraints name the exact failure modes — escape hatches, unvalidated
input, swallowed errors, untested core logic, a dirty build; the
self-check section forces proof before the word "shipped" (test log,
three boundary runs, architecture note); and the five placeholders keep
one formula adaptable to any project instead of one throwaway prompt.

## Running it

```sh
python3 main.py
```

The script reads the formula from `entry.txt`, checks it first — 1–1000
characters, not only white space, all four sections present, all five
placeholders present exactly once — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
it. After writing, it reads the file back to confirm the emitted text
matches the recorded formula exactly.

## Bounty

- Competition: https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
- Prize: $2 across 10 places ($0.63 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 / $0.07 / $0.05 / $0.04 / $0.02)
- Entry: `entry.txt`
