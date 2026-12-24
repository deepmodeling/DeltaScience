# Multi-objective PARP1 lead optimization

English · [简体中文](README_zh.md)

[CSTR 31254.49.DELTASCIENCE.V1.C.01](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.01)

Evaluate candidate molecules against the specified affinity, solubility, drug-likeness and structural diversity criteria.

Read the [task instructions](instruction.md) for the scientific criteria and submission format. The [Harbor configuration](task.toml) sets the runtime limits.

Solver 18,000 s · Verifier 86,400 s

Files transferred to the isolated verifier

- `/workspace/solution.json`

See the [continuous scoring rules](scoring.json). The legacy pass criterion is separate from the reward.

Build the [solver](environment/Dockerfile) and [verifier](tests/Dockerfile) in separate contexts. See the [collection guide](../../README.md) for commands.
