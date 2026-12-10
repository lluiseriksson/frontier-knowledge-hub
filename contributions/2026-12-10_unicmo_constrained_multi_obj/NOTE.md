# Pretraining Generalizable Optimizers for Constrained Multi-Objective Optimization (`arXiv:2612.15448`)

- **Cycle:** `#3396` | **Contrib:** `#26766` | **Sweep:** `#29857`
- **Opportunity ID:** `OPP-2026-12-10-29762`
- **Domain:** `Machine Learning (cs.LG); Artificial Intelligence (cs.AI); Neural and Evolutionary Computing (cs.NE)`
- **Python Verifier (`-W error`):** [`verify_unicmo_constrained_multi_obj.py`](./verify_unicmo_constrained_multi_obj.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d0c928a66df3e3a458ffc63d081542c5ead1780bd4eed4317bb9e0ffd595cf6d`
- **Lean 4.36.0 Module:** [`UnicmoConstrainedMultiObj.lean`](./UnicmoConstrainedMultiObj.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact constraint-violation feasibility sum CV(x) = sum max(0, c_i(x)) == 0 iff feasible (eq:cv), constrained Pareto dominance & convex routing normalization (eq [7]), and differential mutation affine combination invariance x_mut = x_a + alpha*(x_b - x_c) (eq [8]).

- Verified 3 exact-Q constrained multi-objective optimization suites confirming CV feasibility, simplex routing weights, and affine differential mutation invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including constraint_violation_sum_nonneg, hypervolume_pareto_addition_strict, and differential_mutation_affine_sum (ALL_ZERO_BAD)
