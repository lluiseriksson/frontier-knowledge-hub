# Sweep #23678 — Where Should the Next Sample Go? A Marginal-Gain Policy for Budgeted Self-Consistency (`arXiv:2612.10487`, Cycle #2557)

- **Date:** 2026-12-09
- **Paper:** *Where Should the Next Sample Go? A Marginal-Gain Policy for Budgeted Self-Consistency*, `arXiv:2612.10487` (`Budgeted Self-Consistency, Marginal-Gain Bandits & LLM Inference (cs.LG)`)
- **Contribution:** [#21447 — `contributions/2026-12-09_self_consistency_marginal_gain/NOTE.md`](../contributions/2026-12-09_self_consistency_marginal_gain/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23583` | **Verifier SHA-256:** `41d30d1b267f0d0acf4377d7ae2e95fd832e57f05877028c71c405cd8cc2b4f7`
- **Verification:** **CLEAN PASS** — `python -W error verify_self_consistency_marginal_gain.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SelfConsistencyMarginalGain.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q marginal gain factorization envelope, budget slack feasibility, and majority-vote tie-switch frontier checks
- Formalized 20 Init-only Lean 4.36.0 theorems including marginal_gain_envelope, budget_step_monotone, and marginal_gain_lower (ALL_ZERO_BAD)
