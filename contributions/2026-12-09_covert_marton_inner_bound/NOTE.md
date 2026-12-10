# Marton's Inner Bound for Covert Communications (`arXiv:2612.09981`)

- **Cycle:** `#2743` | **Contrib:** `#22763` | **Sweep:** `#25199`
- **Opportunity ID:** `OPP-2026-12-09-25104`
- **Domain:** `Information Theory, Covert Broadcast Communications (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_covert_marton_bound.py`](./verify_covert_marton_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7de79cd996c5da56ee9e08d3c4fc38d3cad4ad1e529624d4f2cc04527b96a1b4`
- **Lean 4.36.0 Module:** [`lean/CovertMartonInnerBound.lean`](./lean/CovertMartonInnerBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Q_0^{x n} product normalization (n=1..5), Neyman chi^2 quadratic scaling & n=3 tensorization, and Marton binning sum-rate 13/10.

- Verified 3 exact-Q suites covering product measures (n=1..5), eps^2 Neyman chi^2 covert divergences with tensorization, and Marton polytope bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including diffSqScaled_nonneg, mixProb_diff_exact, and tensorChi1Plus_prod_nonneg (ALL_ZERO_BAD)
