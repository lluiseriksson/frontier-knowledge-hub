# A Counterexample to a Smoothness Problem for Sums of Ridge Functions (`arXiv:2612.10456`)

- **Cycle:** `#2567` | **Contrib:** `#21457` | **Sweep:** `#23688`
- **Opportunity ID:** `OPP-2026-12-09-23593`
- **Domain:** `Classical Analysis, Ridge Function Sums & Additive Derivations (math.CA)`
- **Python Verifier (`-W error`):** [`verify_ridge_sum_cauchy_deriv.py`](./verify_ridge_sum_cauchy_deriv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=52575565ecdeeaed49f5f376422b9396227cab22a4757ae2dbd4da0725cc8e21`
- **Lean 4.36.0 Module:** [`lean/RidgeSumCauchyDeriv.lean`](./lean/RidgeSumCauchyDeriv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies directional ridge annihilation (b_k d_x - a_k d_y) f_k(a_k x + b_k y) = 0, Cauchy Q-linear additivity, and Q-derivation Leibniz rule.

- Verified 3 exact-Q ridge PDE operator annihilation, Q-linear additive functional, and Q-derivation Leibniz identity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ridge_annihilation_exact, cauchy_map_additive, and cauchy_map_scale (ALL_ZERO_BAD)
