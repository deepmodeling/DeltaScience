# Non-affine shear response in amorphous solids

English · [简体中文](README_zh.md)

[CSTR 31254.49.DELTASCIENCE.V1.CWQ.3](https://cstr.cn/31254.49.DELTASCIENCE.V1.CWQ.3)

Compute shear moduli and non-affine corrections for three glass geometries in two shear modes.

Read the [task instructions](instruction.md) for the scientific criteria and submission format. The [Harbor configuration](task.toml) sets the runtime limits.

Solver 57,600 s · Verifier 600 s

Submit files in /workspace/outputs. The verifier runs in the same environment.

See the [continuous scoring rules](scoring.json). The legacy pass criterion is separate from the reward.

Build the [environment](environment/Dockerfile). The runner stages tests/ at /tests after the submission. Run /tests/test.sh.

See the [collection guide](../../README.md) for the full task catalog.
