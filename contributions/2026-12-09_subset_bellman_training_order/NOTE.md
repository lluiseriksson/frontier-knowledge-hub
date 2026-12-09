# Regret-Me-Not: Certifying Training Order via Subset-Bellman Inequalities (`arXiv:2612.10093`)

- **Cycle:** `#2700` | **Contrib:** `#22305` | **Sweep:** `#24711`
- **Opportunity ID:** `OPP-2026-12-09-24616`
- **Domain:** `Machine Learning & Optimization, Training-Order Certification (cs.LG, math.OC, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_subset_bellman_training_order.py`](./verify_subset_bellman_training_order.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a1f2a3ec639de31172c02de49f22f1ec6b6c921eb6d029607d74957939eb11e1`
- **Lean 4.36.0 Module:** [`lean/SubsetBellmanTrainingOrder.lean`](./lean/SubsetBellmanTrainingOrder.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive training-order permutation regret R(pi) = L(pi) - L* >= 0, perturbed affine contraction, and Subset-Bellman telescoping.

- Verified 3 exact-Q exhaustive permutation training-order suites (3! orders), quadratic loss minima L*, and zero-regret commutative maps
- Formalized 20 Init-only Lean 4.36.0 theorems including regret_nonneg_of_optimal, subset_bellman_telescoping, and box_contraction_scaling (ALL_ZERO_BAD)
