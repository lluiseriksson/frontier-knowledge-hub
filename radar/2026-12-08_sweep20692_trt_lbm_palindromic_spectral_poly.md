# Sweep #20692 — Spectral limitations of stiff Darcy forcing in TRT lattice Boltzmann methods and a constructive pressure-consistent remedy (`arXiv:2612.11195`, Cycle #2240)

- **Date:** 2026-12-08
- **Paper:** *Spectral limitations of stiff Darcy forcing in TRT lattice Boltzmann methods and a constructive pressure-consistent remedy*, `arXiv:2612.11195` (`Two-Relaxation-Time LBM & Stiff Darcy Flows (physics.comp-ph, physics.flu-dyn)`)
- **Contribution:** [#18906 — `contributions/2026-12-08_trt_lbm_palindromic_spectral_poly/NOTE.md`](../contributions/2026-12-08_trt_lbm_palindromic_spectral_poly/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20722` | **Verifier SHA-256:** `7e56feb1ef20641a627f9e5dee54f19a0b415e46549393e7cf96380525bb1ff0`
- **Verification:** **CLEAN PASS** — `python -W error verify_trt_lbm_palindromic_spectral_poly.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TrtLbmPalindromicSpectralPoly.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q TRT parameter pairs confirming palindromic spectral discriminant factorization and root multiplication
- Formalized 20 Init-only Lean 4.36.0 theorems including discQ_eq_factored, trtPoly_at_one, and discQ_nonneg_unit (ALL_ZERO_BAD)
