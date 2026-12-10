# Sweep #28913 — Analysis of a continuous-trace hybrid two-scale method with residual-based artificial diffusion for convection-diffusion-reaction problems (`arXiv:2612.08346`, Cycle #3342)

- **Date:** 2026-12-10
- **Paper:** *Analysis of a continuous-trace hybrid two-scale method with residual-based artificial diffusion for convection-diffusion-reaction problems*, `arXiv:2612.08346` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25927 — `contributions/2026-12-10_hybrid_two_scale_artificial_diffusion/NOTE.md`](../contributions/2026-12-10_hybrid_two_scale_artificial_diffusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28818` | **Verifier SHA-256:** `dc16136db0cf8f9b0a83d8a842d253344bce638c6119ef248d9d2027e094bdb0`
- **Verification:** **CLEAN PASS** — `python -W error verify_hybrid_two_scale_artificial_diffusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HybridTwoScaleArtificialDiffusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q finite-element PDE suites confirming periodic skew cancellation, coercivity lower bound, and positive artificial-diffusion contribution 7
- Formalized 20 Init-only Lean 4.36.0 theorems including coercivity_energy_lower, artificial_diff_positive_margin, and poincare_subspace_domination (ALL_ZERO_BAD)
