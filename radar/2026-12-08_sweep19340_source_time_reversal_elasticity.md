# Sweep #19340 — Source Time Reversal Method in Elasticity with Regularization by Mollifiers (`arXiv:2612.11581`, Cycle #1778)

- **Date:** 2026-12-08
- **Paper:** *Source Time Reversal Method in Elasticity with Regularization by Mollifiers*, `arXiv:2612.11581` (`Numerical Analysis & Elasticity Inverse Problems (math.NA, math.AP)`)
- **Contribution:** [#17949 — `contributions/2026-12-08_source_time_reversal_elasticity/NOTE.md`](../contributions/2026-12-08_source_time_reversal_elasticity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19370` | **Verifier SHA-256:** `420ac5e8098b91fd79b3f554e96f668fe0c51625f8b6bcf98bf418b75ff023c1`
- **Verification:** **CLEAN PASS** — `python -W error verify_source_time_reversal_elasticity.py` -> `CHECKS=78`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SourceTimeReversalElasticity.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Fourier regularization denominator lower bounds d_beta(omega) >= min(gamma_0^2/4, (1 - phi_hat(omega_0))^2), filter stability, and Lame wave-speed gaps c_P^2 > c_S^2
- Formalized 20 Init-only Lean 4.36.0 theorems for denominator coercivity under spectral dichotomy, Lame wave-speed separation, and regularization monotonicity (ALL_ZERO_BAD)
