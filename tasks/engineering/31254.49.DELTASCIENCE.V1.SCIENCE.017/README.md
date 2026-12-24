# LiSi crystal structure and formation energy

English · [简体中文](README_zh.md)

[CSTR 31254.49.DELTASCIENCE.V1.SCIENCE.017](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.017)

Relax LiSi and its elemental references, then evaluate energy, voltage and charge transfer.

Read the [task instructions](instruction.md) for the scientific criteria and submission format. The [Harbor configuration](task.toml) sets the runtime limits.

Solver 28,800 s · Verifier 600 s

Files transferred to the isolated verifier

- `/app/outputs`

See the [continuous scoring rules](scoring.json). The legacy pass criterion is separate from the reward.

Build the [solver](environment/Dockerfile) and [verifier](tests/Dockerfile) in separate contexts. See the [collection guide](../../README.md) for commands.
