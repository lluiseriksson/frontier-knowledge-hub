# Sweep #28382 — Disentangling learning-rate shifts from strategy switches in human reward learning (`arXiv:2612.08619`, Cycle #3256)

- **Date:** 2026-12-10
- **Paper:** *Disentangling learning-rate shifts from strategy switches in human reward learning*, `arXiv:2612.08619` (`Machine Learning / Statistics Methodology (cs.LG; stat.ME)`)
- **Contribution:** [#25511 — `contributions/2026-12-10_stars_rl_strategy_switch/NOTE.md`](../contributions/2026-12-10_stars_rl_strategy_switch/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28287` | **Verifier SHA-256:** `3fc5838f6ad41a6da9c33684ce8ec4da93970448f43d2ee52a994d1b17ab8005`
- **Verification:** **CLEAN PASS** — `python -W error verify_stars_rl_strategy_switch.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StarsRlStrategySwitch.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q reward-learning suites confirming Rescorla-Wagner convex hull confinement Q -> 335/512, generalization sum invariance, and IGT persistence recurrence 9/5
- Formalized 20 Init-only Lean 4.36.0 theorems including convex_hull_lower_bound, generalization_weight_sum_invariant, and softmax_shift_diff_invariant (ALL_ZERO_BAD)
