# Cusp Sum Rules in CFTs with Line Defects (`arXiv:2612.09858`)

- **Cycle:** `#2806` | **Contrib:** `#23196` | **Sweep:** `#25707`
- **Opportunity ID:** `OPP-2026-12-10-25612`
- **Domain:** `Conformal Field Theory & Line Defects, Cusp Sum Rules (hep-th)`
- **Python Verifier (`-W error`):** [`verify_cusp_sum_rules.py`](./verify_cusp_sum_rules.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dd8ae7972078ed0986a5a8bba376560811e70a4363454ddd3729d05fad279602`
- **Lean 4.36.0 Module:** [`lean/CuspSumRulesDefects.lean`](./lean/CuspSumRulesDefects.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conformal cross-ratio Plucker identity (x=9/19, 1-x=10/19) with affine invariance, Z2xZ2 cusp Gamma parity (27269/181440), and exact sum-rule moments (1/30).

- Verified 3 exact-Q suites covering 1D cross-ratio Plucker/conformal invariance, bremsstrahlung & quartic Gamma(phi,theta) expansion, and beta-kernel moments
- Formalized 20 Init-only Lean 4.36.0 theorems including plucker_cross_ratio_identity, poly_x2_x_1_nonneg_scaled, and ordered_times_cross_pos (ALL_ZERO_BAD)
