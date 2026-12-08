# Spectral limitations of stiff Darcy forcing in TRT lattice Boltzmann methods and a constructive pressure-consistent remedy (`arXiv:2612.11195`)

- **Cycle:** `#2240` | **Contrib:** `#18906` | **Sweep:** `#20692`
- **Opportunity ID:** `OPP-2026-12-08-20722`
- **Domain:** `Two-Relaxation-Time LBM & Stiff Darcy Flows (physics.comp-ph, physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_trt_lbm_palindromic_spectral_poly.py`](./verify_trt_lbm_palindromic_spectral_poly.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7e56feb1ef20641a627f9e5dee54f19a0b415e46549393e7cf96380525bb1ff0`
- **Lean 4.36.0 Module:** [`lean/TrtLbmPalindromicSpectralPoly.lean`](./lean/TrtLbmPalindromicSpectralPoly.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies TRT-LBM palindromic interface spectral discriminant (1+st)^2 - (s+t)^2 = (1-s^2)(1-t^2) >= 0 and bounce-back eigenvalue annihilation.

- Verified 3 exact-Q TRT parameter pairs confirming palindromic spectral discriminant factorization and root multiplication
- Formalized 20 Init-only Lean 4.36.0 theorems including discQ_eq_factored, trtPoly_at_one, and discQ_nonneg_unit (ALL_ZERO_BAD)
