# Weighted L_p-theory for degenerate and singular elliptic equations with variably partially BMO coefficients (`arXiv:2612.10565`)

- **Cycle:** `#2536` | **Contrib:** `#21426` | **Sweep:** `#23657`
- **Opportunity ID:** `OPP-2026-12-09-23562`
- **Domain:** `Weighted Elliptic PDEs, Muckenhoupt A_p Weights & Partially BMO Coefficients (math.AP)`
- **Python Verifier (`-W error`):** [`verify_muckenhoupt_weighted_elliptic.py`](./verify_muckenhoupt_weighted_elliptic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=af75290ff74894924e44d52176fb691c683014b63c3162bf87758f2d51920c63`
- **Lean 4.36.0 Module:** [`lean/MuckenhouptWeightedElliptic.lean`](./lean/MuckenhouptWeightedElliptic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies A_p power-weight characteristic bounds, doubling weight envelope stability, and Harnack-log psi(x)/psi(y) bounds.

- Verified 3 exact-Q Muckenhoupt A_p ratio, half-space weight product, and Harnack gradient-log bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including muckenhoupt_char_ge_one, weighted_ellip_coercive, and bmo_osc_nonneg (ALL_ZERO_BAD)
