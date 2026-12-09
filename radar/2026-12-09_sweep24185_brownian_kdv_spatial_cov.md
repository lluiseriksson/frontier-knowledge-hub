# Sweep #24185 — Boundary singularity and renormalization for linear evolution PDEs with Brownian boundary data (`arXiv:2612.10307`, Cycle #2619)

- **Date:** 2026-12-09
- **Paper:** *Boundary singularity and renormalization for linear evolution PDEs with Brownian boundary data*, `arXiv:2612.10307` (`Probability, Mathematical Physics & Linear KdV PDEs (math.PR, math-ph, math.AP)`)
- **Contribution:** [#21854 — `contributions/2026-12-09_brownian_kdv_spatial_cov/NOTE.md`](../contributions/2026-12-09_brownian_kdv_spatial_cov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24090` | **Verifier SHA-256:** `5d0808a5a5e12007364ccd5a953b38ecfcdbe2bdf9c7efd4f6a4813c39efe76a`
- **Verification:** **CLEAN PASS** — `python -W error verify_brownian_kdv_spatial_cov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BrownianKdvSpatialCov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q degree-4 KdV spatial covariance PSD gap factorization, homogeneity/renormalization ratio, and Q[alpha]/(alpha^2+alpha+1) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including k_denom_double_identity, k_denom_ge_3xy, and k_scale_denom (ALL_ZERO_BAD)
