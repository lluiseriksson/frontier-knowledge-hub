# Sweep #28337 — Density-Gradient Mean-Field Games (`arXiv:2612.08763`, Cycle #3211)

- **Date:** 2026-12-10
- **Paper:** *Density-Gradient Mean-Field Games*, `arXiv:2612.08763` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25466 — `contributions/2026-12-10_density_gradient_mfg/NOTE.md`](../contributions/2026-12-10_density_gradient_mfg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28242` | **Verifier SHA-256:** `ca66cb666ca2ed6691c2322b792482c73d74d029949cbd5ab6407bf0807b46ca`
- **Verification:** **CLEAN PASS** — `python -W error verify_density_gradient_mfg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DensityGradientMfg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q MFG PDE suites confirming bounded directional regularization, positive parabolic Holder exponent eta in (0, 1), and Ehrling estimate 9 <= 12
- Formalized 20 Init-only Lean 4.36.0 theorems including directional_phi_cleared_gap, sobolev_eta_positive, and directional_cost_monotone (ALL_ZERO_BAD)
