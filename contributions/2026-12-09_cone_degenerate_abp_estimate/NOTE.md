# Alexandrov-Bakelman-Pucci estimate for cone degenerate quasilinear elliptic equations (`arXiv:2612.10280`)

- **Cycle:** `#2630` | **Contrib:** `#21865` | **Sweep:** `#24196`
- **Opportunity ID:** `OPP-2026-12-09-24101`
- **Domain:** `Analysis of PDEs, Cone Degenerate Elliptic Equations (math.AP)`
- **Python Verifier (`-W error`):** [`verify_cone_degenerate_abp_estimate.py`](./verify_cone_degenerate_abp_estimate.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43952523d1aa9eea58508d1f5f79397c3880665b4b7f41ff771ffe3e132d32a9`
- **Lean 4.36.0 Module:** [`lean/ConeDegenerateAbpEstimate.lean`](./lean/ConeDegenerateAbpEstimate.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies u = u^+ - u^- duality, cone weight conservation (n - p + 1) + (p - 2) = n - 1, and ABP p-homogeneity.

- Verified 3 exact-Q ABP envelope duality, cone prefactor exponent invariance, and scaling homogeneity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including u_pos_minus_u_neg, cone_weight_cancel, and abp_scale_homogeneous (ALL_ZERO_BAD)
