# Sweep #27271 — DESI Observationally Compatible String-Inspired Gravity (`arXiv:2612.09251`, Cycle #3035)

- **Date:** 2026-12-10
- **Paper:** *DESI Observationally Compatible String-Inspired Gravity*, `arXiv:2612.09251` (`Cosmology & General Relativity (astro-ph.CO; gr-qc)`)
- **Contribution:** [#24550 — `contributions/2026-12-10_desi_string_gaussbonnet/NOTE.md`](../contributions/2026-12-10_desi_string_gaussbonnet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27176` | **Verifier SHA-256:** `2b5ccf73fe6679f2f3bf252d5829f7028f8ab15a6ac1acb5887eafc585bae787`
- **Verification:** **CLEAN PASS** — `python -W error verify_desi_gb.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DESIStringGaussBonnet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q FRW cosmological suites covering Ricci-Gauss-Bonnet decoupling, matter-radiation equality a_eq = X_r, and continuity exponents
- Formalized 20 Init-only Lean 4.36.0 theorems including frw_ricci_gauss_bonnet_identity, de_sitter_gb_ricci_sq, and deceleration_ricci_form (ALL_ZERO_BAD)
