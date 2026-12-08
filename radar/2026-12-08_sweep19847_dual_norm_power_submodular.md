# Sweep #19847 — A Dual-Norm Power Method for Nonlinear Eigenproblems and an Application to Submodular Set Functions (`arXiv:2612.11375`, Cycle #1840)

- **Date:** 2026-12-08
- **Paper:** *A Dual-Norm Power Method for Nonlinear Eigenproblems and an Application to Submodular Set Functions*, `arXiv:2612.11375` (`Spectral Theory & Submodular Optimization (math.SP)`)
- **Contribution:** [#18351 — `contributions/2026-12-08_dual_norm_power_submodular/NOTE.md`](../contributions/2026-12-08_dual_norm_power_submodular/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19877` | **Verifier SHA-256:** `390df163a823142462597823b6d1e3ed38bf999763a96173ff1ee5b4a7a2132a`
- **Verification:** **CLEAN PASS** — `python -W error verify_dual_norm_power_submodular.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DualNormPowerSubmodular.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Fenchel-Young equality <zeta, u> = ||u||_inf ||zeta||_1, strictly ascending dual Rayleigh quotients across 5 power steps, and Lovasz cut subadditivity
- Formalized 20 Init-only Lean 4.36.0 theorems for Rayleigh quotient sandwich bounds, homogeneous Lovasz cut scaling, and steady-state equality chains (ALL_ZERO_BAD)
