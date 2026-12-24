# Reference Configuration

- `reference.json` contains the published quasi-axisymmetric stellarator boundary from Landreman & Paul (*Phys. Rev. Lett.* 128, 035001, 2022).
- `reference_metrics.json` records the corresponding physical diagnostics computed under the same VMEC/BOOZER/NEO/SIMPLE pipeline.
- `solve.sh` is an evaluation-side reference script and is strictly excluded from the agent execution container; agents optimize from the simple circular-torus initialization.
- Note on the binary acceptance criterion: under the binary threshold ($A \le 6$ with all physics constraints satisfied), the historical published configuration has $A = 6.00001199344794 > 6$, so replaying `reference_metrics.json` against the binary gate yields `0` (whereas a tighter optimization with $A \le 6$ is required to pass).
