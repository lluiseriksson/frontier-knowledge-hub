# Population Robustness and Uncertainty Quantification under Local Tilts (`arXiv:2612.10912`)

- **Cycle:** `#1956` | **Contrib:** `#18467` | **Sweep:** `#19963`
- **Opportunity ID:** `OPP-2026-12-08-19993`
- **Domain:** `Statistics Theory (math.ST)`
- **Python Verifier (`-W error`):** [`verify_local_tilt_population_robustness.py`](./verify_local_tilt_population_robustness.py) — `CHECKS=103`, `OVERALL: ALL PASS`, `CERT_SHA256=2f2a561a8246ef3d373cac487c7cda6be45d06cf53e49e7746291049e4a08105`
- **Lean 4.36.0 Module:** [`lean/LocalTiltPopulationRobustness.lean`](./lean/LocalTiltPopulationRobustness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Quantifies worst-case local distribution shifts via directional influence functional nabla theta_0[h] = -H_0^{-1} P[h nabla ell], Glivenko-Cantelli product polarization, and quadratic convexity gaps.

- Verified 103 exact-Q product polarization bounds, tilted quadratic linear-response expansions, and sign-jump subgradient inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including polarization_product_exact, tiltedLoss_nonneg_weight, and empirical_stability_floor (ALL_ZERO_BAD)
