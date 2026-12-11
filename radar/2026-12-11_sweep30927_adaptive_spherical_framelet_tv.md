# Sweep #30927 — Adaptive Spherical Framelet-TV Regularization on Nested Spherical Designs (`arXiv:2612.17168`, Cycle #3576)

- **Date:** 2026-12-11
- **Paper:** *Adaptive Spherical Framelet-TV Regularization on Nested Spherical Designs*, `arXiv:2612.17168` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#27691 — `contributions/2026-12-11_adaptive_spherical_framelet_tv/NOTE.md`](../contributions/2026-12-11_adaptive_spherical_framelet_tv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30387` | **Verifier SHA-256:** `4ef5f165d39824daf6c651c1fcaedc7ddaaf9c455e7919367084af000c4325dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_adaptive_spherical_framelet_tv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdaptiveSphericalFrameletTv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spherical-harmonics suites confirming dim(Pi_L) = (L+1)^2, nested T-design quadrature, and Loris-Verhoeven spectral norm bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including spherical_harmonic_dim_inductive_step, parseval_energy_conservation, and bandlimit_l25_dim_676 (ALL_ZERO_BAD)
