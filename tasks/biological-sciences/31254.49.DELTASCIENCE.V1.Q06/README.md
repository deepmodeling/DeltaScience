# Bridge normalization across 42 TMT batches

English · [简体中文](README_zh.md)

[CSTR 31254.49.DELTASCIENCE.V1.Q06](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q06)

Reconstruct protein profiles and identify which contrasts survive within-batch centering.

Read the [task instructions](instruction.md) for the scientific criteria and submission format. The [Harbor configuration](task.toml) sets the runtime limits.

Solver 7,200 s · Verifier 1,800 s

Files transferred to the isolated verifier

- `/workspace/output`

The binary reward indicates completion. The native score is reported separately as native_score in reward.json.

The verifier build joins the two parts of the reference table and checks its SHA-256 before grading. Keep both parts in the build context.

The [input index](environment/public/input_index.json) records the checksums of the distributed inputs.

Build the [solver](environment/Dockerfile) and [verifier](tests/Dockerfile) in separate contexts. See the [collection guide](../../README.md) for commands.
