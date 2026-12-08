# A Dual-Norm Power Method for Nonlinear Eigenproblems and an Application to Submodular Set Functions (`arXiv:2612.11375`)

- **Cycle:** `#1840` | **Contrib:** `#18351` | **Sweep:** `#19847`
- **Opportunity ID:** `OPP-2026-12-08-19877`
- **Domain:** `Spectral Theory & Submodular Optimization (math.SP)`
- **Python Verifier (`-W error`):** [`verify_dual_norm_power_submodular.py`](./verify_dual_norm_power_submodular.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=390df163a823142462597823b6d1e3ed38bf999763a96173ff1ee5b4a7a2132a`
- **Lean 4.36.0 Module:** [`lean/DualNormPowerSubmodular.lean`](./lean/DualNormPowerSubmodular.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves monotone Rayleigh ascent R_*(zeta^k) <= R_*(zeta^{k+1}), dual-eigenvector steady states, and submodular Lovasz-extension nonlinear eigenvalue convergence.

- Verified exact Q Fenchel-Young equality <zeta, u> = ||u||_inf ||zeta||_1, strictly ascending dual Rayleigh quotients across 5 power steps, and Lovasz cut subadditivity
- Formalized 20 Init-only Lean 4.36.0 theorems for Rayleigh quotient sandwich bounds, homogeneous Lovasz cut scaling, and steady-state equality chains (ALL_ZERO_BAD)
