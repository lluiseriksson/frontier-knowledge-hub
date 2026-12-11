# Sweep #30904 — Pathwise nonuniqueness among nonnegative solutions to the density SPDE of super-Brownian motion (`arXiv:2612.17220`, Cycle #3553)

- **Date:** 2026-12-11
- **Paper:** *Pathwise nonuniqueness among nonnegative solutions to the density SPDE of super-Brownian motion*, `arXiv:2612.17220` (`Probability (math.PR)`)
- **Contribution:** [#27668 — `contributions/2026-12-11_super_brownian_spde_nonuniqueness/NOTE.md`](../contributions/2026-12-11_super_brownian_spde_nonuniqueness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30364` | **Verifier SHA-256:** `2587afa3e99f41b9d24b96622320e7912fbe42addcb1fb2309454d1926ee2d5f`
- **Verification:** **CLEAN PASS** — `python -W error verify_super_brownian_spde_nonuniqueness.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SuperBrownianSpdeNonuniqueness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stochastic-PDE suites confirming tent L^1 = 1 mass, regularized diffusion square identity, and positive L^2 separation under zero-sum drifts
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_eq_completing_square, symmetric_drift_separation_sq, and separation_box_area_twelve (ALL_ZERO_BAD)
