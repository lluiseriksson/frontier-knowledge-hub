# Disentangling learning-rate shifts from strategy switches in human reward learning (`arXiv:2612.08619`)

- **Cycle:** `#3256` | **Contrib:** `#25511` | **Sweep:** `#28382`
- **Opportunity ID:** `OPP-2026-12-10-28287`
- **Domain:** `Machine Learning / Statistics Methodology (cs.LG; stat.ME)`
- **Python Verifier (`-W error`):** [`verify_stars_rl_strategy_switch.py`](./verify_stars_rl_strategy_switch.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3fc5838f6ad41a6da9c33684ce8ec4da93970448f43d2ee52a994d1b17ab8005`
- **Lean 4.36.0 Module:** [`StarsRlStrategySwitch.lean`](./StarsRlStrategySwitch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Rescorla-Wagner convex update trajectory Q -> 335/512 (eq:huysupdate), asymmetric generalization barycenter invariance Delta Q_tilde(0) + Delta Q_tilde(1) = 3/5 (eq:prtchoice), and IGT deck choice/forgetting updates K -> 9/5 (eq:igtutility).

- Verified 3 exact-Q reward-learning suites confirming Rescorla-Wagner convex hull confinement Q -> 335/512, generalization sum invariance, and IGT persistence recurrence 9/5
- Formalized 20 Init-only Lean 4.36.0 theorems including convex_hull_lower_bound, generalization_weight_sum_invariant, and softmax_shift_diff_invariant (ALL_ZERO_BAD)
