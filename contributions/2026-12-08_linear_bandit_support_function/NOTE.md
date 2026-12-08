# Optimal-Value Estimation in Linear Bandits: Geometry, Randomization, and Adaptivity (`arXiv:2612.11476`)

- **Cycle:** `#2125` | **Contrib:** `#18791` | **Sweep:** `#20577`
- **Opportunity ID:** `OPP-2026-12-08-20607`
- **Domain:** `Linear Bandits & Convex Support Geometry (cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_linear_bandit_support_function.py`](./verify_linear_bandit_support_function.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=aa3bd306abe154b5adb3ff17a8f396eaac7c167af046e55713820d57b57d36a9`
- **Lean 4.36.0 Module:** [`lean/LinearBanditSupportFunction.lean`](./lean/LinearBanditSupportFunction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear bandit support function subadditivity, positive scaling, cube L1 equivalence, and degree-2 Chebyshev proxy error 1/8.

- Verified 4 exact-Q hypercube [-1, 1]^3 support evaluations and equioscillation error bound 1/8 on [-1, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including sup2_subadd, absVal_eq_sup2, and cheb2Gap8_pos (ALL_ZERO_BAD)
