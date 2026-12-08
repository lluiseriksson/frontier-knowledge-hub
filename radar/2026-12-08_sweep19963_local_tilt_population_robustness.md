# Sweep #19963 — Population Robustness and Uncertainty Quantification under Local Tilts (`arXiv:2612.10912`, Cycle #1956)

- **Date:** 2026-12-08
- **Paper:** *Population Robustness and Uncertainty Quantification under Local Tilts*, `arXiv:2612.10912` (`Statistics Theory (math.ST)`)
- **Contribution:** [#18467 — `contributions/2026-12-08_local_tilt_population_robustness/NOTE.md`](../contributions/2026-12-08_local_tilt_population_robustness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19993` | **Verifier SHA-256:** `2f2a561a8246ef3d373cac487c7cda6be45d06cf53e49e7746291049e4a08105`
- **Verification:** **CLEAN PASS** — `python -W error verify_local_tilt_population_robustness.py` -> `CHECKS=103`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LocalTiltPopulationRobustness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 103 exact-Q product polarization bounds, tilted quadratic linear-response expansions, and sign-jump subgradient inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including polarization_product_exact, tiltedLoss_nonneg_weight, and empirical_stability_floor (ALL_ZERO_BAD)
