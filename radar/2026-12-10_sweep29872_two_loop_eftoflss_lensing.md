# Sweep #29872 — Constraining the two-loop EFTofLSS dark matter counterterms with weak lensing (`arXiv:2612.15432`, Cycle #3411)

- **Date:** 2026-12-10
- **Paper:** *Constraining the two-loop EFTofLSS dark matter counterterms with weak lensing*, `arXiv:2612.15432` (`Cosmology and Nongalactic Astrophysics (astro-ph.CO)`)
- **Contribution:** [#26781 — `contributions/2026-12-10_two_loop_eftoflss_lensing/NOTE.md`](../contributions/2026-12-10_two_loop_eftoflss_lensing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29777` | **Verifier SHA-256:** `d71f764cef746f0fc8ba6c4e9084c12e215827368d5153b8fe79e375d441f802`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_loop_eftoflss_lensing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoLoopEftoflssLensing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q EFTofLSS weak-lensing suites confirming counterterm k^2 damping, CMB+DES S_8 tension & joint precision gain, and Limber kernel midpoint bound
- Formalized 20 Init-only Lean 4.36.0 theorems including eft_counterterm_damping_sign, limber_kernel_midpoint_max, and eft_counterterm_k_squared_scaling (ALL_ZERO_BAD)
