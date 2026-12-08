# Sweep #20041 — EVATalk: Accurate and Diverse Speech-driven 3D Facial Animation Synthesis with Empirical Variational Autoencoders (`arXiv:2612.11716`, Cycle #2034)

- **Date:** 2026-12-08
- **Paper:** *EVATalk: Accurate and Diverse Speech-driven 3D Facial Animation Synthesis with Empirical Variational Autoencoders*, `arXiv:2612.11716` (`3D Variational Dynamics & Finite Differences (cs.CV)`)
- **Contribution:** [#18545 — `contributions/2026-12-08_evatalk_temporal_variational_geometry/NOTE.md`](../contributions/2026-12-08_evatalk_temporal_variational_geometry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20071` | **Verifier SHA-256:** `cee79365fc13ce5814d2e4ab7795bcf4e88c0a24c5c93fcb0eeda1b98936d55d`
- **Verification:** **CLEAN PASS** — `python -W error verify_evatalk_temporal_variational_geometry.py` -> `CHECKS=19`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EvatalkTemporalVariationalGeometry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 19 exact-Q finite-difference nullspaces, upper-face L1 relative errors, Pearson/KL divergence bounds, and lambda_KL loss monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including accelDiff_affine_zero, evaLoss_nonneg, and evaLoss_monotone_lam (ALL_ZERO_BAD)
