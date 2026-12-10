# DISTINCTA: Separating Distribution Matching from Discovery in Crystal Generation (`arXiv:2612.09074`)

- **Cycle:** `#3086` | **Contrib:** `#24976` | **Sweep:** `#27767`
- **Opportunity ID:** `OPP-2026-12-10-27672`
- **Domain:** `Machine Learning & Materials Science (cs.LG; cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_crystal_distincta.py`](./verify_crystal_distincta.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=00014237560b5ae2a9d2c8034106745d8fb1f3de684daee2df9446297208b163`
- **Lean 4.36.0 Module:** [`CrystalDistincta.lean`](./CrystalDistincta.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted physical-kernel MMD^2(P,Q) = ||mu_P - mu_Q||_W^2 >= 0 eq:mmd, clipped rate agreement s_T eq:rate-agreement, collapse mixture calibration eq:pi-from-target, and energy above hull EaH.

- Verified 3 exact-Q distribution-matching suites confirming exact empirical MMD identity, clipped retention/agreement ratios in [0,1], and MLIP hull calibration
- Formalized 20 Init-only Lean 4.36.0 theorems including mmd_linear_kernel_identity, rate_product_monotone_bound, and collapse_mixture_sum_weights (ALL_ZERO_BAD)
