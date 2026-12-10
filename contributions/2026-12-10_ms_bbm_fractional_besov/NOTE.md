# Necessary and Sufficient Conditions for the MS and BBM Formulas in Fractional Sobolev and Besov Spaces (`arXiv:2612.08998`)

- **Cycle:** `#3122` | **Contrib:** `#25012` | **Sweep:** `#27803`
- **Opportunity ID:** `OPP-2026-12-10-27708`
- **Domain:** `Functional Analysis / PDEs / Classical Analysis (math.FA; math.AP; math.CA; math.MG; math.PR)`
- **Python Verifier (`-W error`):** [`verify_ms_bbm_fractional_besov.py`](./verify_ms_bbm_fractional_besov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8a6c42380754ff534692cbd0c2fb8164e0dc64bd2e6a53224a0d85a0aeeadbe2`
- **Lean 4.36.0 Module:** [`MsBbmFractionalBesov.lean`](./MsBbmFractionalBesov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Maz'ya-Shaposhnikova disjoint-support factor 2 limit ||Delta_z u||_2^2 = 2||u||_2^2 eq:MSsmooth, dyadic shell escape vs Besov Condition (B) cond:B, and difference linearity.

- Verified 3 exact-Q Sobolev/Besov kernel suites confirming exact factor-2 MS energy separation, escape-ball mass partition + Condition (B) bounds, and Gagliardo triangle laws
- Formalized 20 Init-only Lean 4.36.0 theorems including l2_difference_expansion, disjoint_support_ms_factor_two, and cauchy_cross_bound_l2 (ALL_ZERO_BAD)
