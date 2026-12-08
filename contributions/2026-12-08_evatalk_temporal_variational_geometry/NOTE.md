# EVATalk: Accurate and Diverse Speech-driven 3D Facial Animation Synthesis with Empirical Variational Autoencoders (`arXiv:2612.11716`)

- **Cycle:** `#2034` | **Contrib:** `#18545` | **Sweep:** `#20041`
- **Opportunity ID:** `OPP-2026-12-08-20071`
- **Domain:** `3D Variational Dynamics & Finite Differences (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_evatalk_temporal_variational_geometry.py`](./verify_evatalk_temporal_variational_geometry.py) — `CHECKS=19`, `OVERALL: ALL PASS`, `CERT_SHA256=cee79365fc13ce5814d2e4ab7795bcf4e88c0a24c5c93fcb0eeda1b98936d55d`
- **Lean 4.36.0 Module:** [`lean/EvatalkTemporalVariationalGeometry.lean`](./lean/EvatalkTemporalVariationalGeometry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies temporal acceleration operator Delta^2 r_k annihilation on affine trajectories r_0 + k*v, upper-face normalized L1 bounds, and lambda_KL-monotone ELBO loss.

- Verified 19 exact-Q finite-difference nullspaces, upper-face L1 relative errors, Pearson/KL divergence bounds, and lambda_KL loss monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including accelDiff_affine_zero, evaLoss_nonneg, and evaLoss_monotone_lam (ALL_ZERO_BAD)
