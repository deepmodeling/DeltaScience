# Solving 100-dimensional PDEs with deep BSDEs

English · [简体中文](README_zh.md)

[CSTR 31254.49.DELTASCIENCE.V1.SCIENCE.023](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.023)

Reproduce numerical solutions, quantify sensitivity and provide training evidence for the reported results.

Read the [task instructions](instruction.md) for the scientific criteria and submission format. The [Harbor configuration](task.toml) sets the runtime limits.

Solver 24,000 s · Verifier 1,800 s

Files transferred to the isolated verifier

- `/app/outputs`

See the [continuous scoring rules](scoring.json). The legacy pass criterion is separate from the reward.

Build the [solver](environment/Dockerfile) and [verifier](tests/Dockerfile) in separate contexts. See the [collection guide](../../README.md) for commands.
