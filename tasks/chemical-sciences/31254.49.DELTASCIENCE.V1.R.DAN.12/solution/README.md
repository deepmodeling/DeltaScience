# Reference Solution Harness (`R-DAN-12`)

- **Active reference**: `solution/checkpoint_aligned_reference.json` (10 covalent replay steps, 5 leaf identities), with shared upstream branch dependency bundled at `solution/dependencies/DAN-API-001.gold_route.json`.
- **Execution**: `solution/solve.sh` invokes `solution/replay_gold.py` through standard native retrosynthesis tools (initialize, query state, predict, exact precursor match, apply observed candidate, stock/chemistry checks, submit, and export). Using `--export-only` verifies and exports `replay_plan.json` without executing live native replay.
- **Isolation**: `solution/` is excluded from the agent container at evaluation time.
- **Scoring contract (`1.0.17`)**: In each evaluation, the grader first scores the designated gold reference (`G`, with gold Q-MULTI set to `0` and no gold bonus), then evaluates up to the top 5 formally submitted routes (`S_i`, six chemical criteria plus quality-filtered Q-MULTI). Reward is `1` if at least one submitted route achieves `S_i >= G`; otherwise `0`. See `instruction.md` and `tests/reward-policy.json` for full rules.
