# Sweep #24711 — Regret-Me-Not: Certifying Training Order via Subset-Bellman Inequalities (`arXiv:2612.10093`, Cycle #2700)

- **Date:** 2026-12-09
- **Paper:** *Regret-Me-Not: Certifying Training Order via Subset-Bellman Inequalities*, `arXiv:2612.10093` (`Machine Learning & Optimization, Training-Order Certification (cs.LG, math.OC, stat.ML)`)
- **Contribution:** [#22305 — `contributions/2026-12-09_subset_bellman_training_order/NOTE.md`](../contributions/2026-12-09_subset_bellman_training_order/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24616` | **Verifier SHA-256:** `a1f2a3ec639de31172c02de49f22f1ec6b6c921eb6d029607d74957939eb11e1`
- **Verification:** **CLEAN PASS** — `python -W error verify_subset_bellman_training_order.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SubsetBellmanTrainingOrder.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exhaustive permutation training-order suites (3! orders), quadratic loss minima L*, and zero-regret commutative maps
- Formalized 20 Init-only Lean 4.36.0 theorems including regret_nonneg_of_optimal, subset_bellman_telescoping, and box_contraction_scaling (ALL_ZERO_BAD)
