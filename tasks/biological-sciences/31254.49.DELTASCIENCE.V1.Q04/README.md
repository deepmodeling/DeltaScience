# Replicate stability of Tet1 methylation effects

English · [简体中文](README_zh.md)

[CSTR 31254.49.DELTASCIENCE.V1.Q04](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q04)

Audit percentage measurements across biological repeats and identify effects that persist across replicates.

Read the [task instructions](instruction.md) for the scientific criteria and submission format. The [Harbor configuration](task.toml) sets the runtime limits.

Solver 7,200 s · Verifier 1,800 s

Files transferred to the isolated verifier

- `/workspace/output`

The binary reward indicates completion. The native score is reported separately as native_score in reward.json.

The [input index](environment/public/input_index.json) records the checksums of the distributed inputs.

Build the [solver](environment/Dockerfile) and [verifier](tests/Dockerfile) in separate contexts. See the [collection guide](../../README.md) for commands.
