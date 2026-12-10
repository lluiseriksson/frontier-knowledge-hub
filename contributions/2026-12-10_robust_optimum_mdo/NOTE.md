# Learning the robust optimum: a single-loop Bayesian framework for multidisciplinary design optimization under uncertainty (`arXiv:2612.08453`)

- **Cycle:** `#3305` | **Contrib:** `#25890` | **Sweep:** `#28876`
- **Opportunity ID:** `OPP-2026-12-10-28781`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_robust_optimum_mdo.py`](./verify_robust_optimum_mdo.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=74439d63744b5f6c2f95f1170e9857c9bc931c63e70ca39d789ea5ee5884bec7`
- **Lean 4.36.0 Module:** [`RobustOptimumMdo.lean`](./RobustOptimumMdo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted surrogate variance identity s^2 = sum w_j mu_j^2 - m^2 = 549/100 via exact pairwise differences (eq:surrogate_robust_objective), penalized fuel quadratic objective 2409/2 (eq:oas_penalized_fuel), and positive expected improvement REI = 3/8.

- Verified 3 exact-Q robust Bayesian MDO suites confirming pairwise surrogate variance 549/100, quadratic penalty evaluation 2409/2, and sample REI gain 3/8
- Formalized 20 Init-only Lean 4.36.0 theorems including objective_dominates_mean, int_sq_nonneg, and variance_nonneg_scaled (ALL_ZERO_BAD)
