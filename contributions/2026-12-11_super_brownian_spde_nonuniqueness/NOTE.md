# Pathwise nonuniqueness among nonnegative solutions to the density SPDE of super-Brownian motion (`arXiv:2612.17220`)

- **Cycle:** `#3553` | **Contrib:** `#27668` | **Sweep:** `#30904`
- **Opportunity ID:** `OPP-2026-12-11-30364`
- **Domain:** `Probability (math.PR)`
- **Python Verifier (`-W error`):** [`verify_super_brownian_spde_nonuniqueness.py`](./verify_super_brownian_spde_nonuniqueness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2587afa3e99f41b9d24b96622320e7912fbe42addcb1fb2309454d1926ee2d5f`
- **Lean 4.36.0 Module:** [`SuperBrownianSpdeNonuniqueness.lean`](./SuperBrownianSpdeNonuniqueness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies super-Brownian density SPDE nonuniqueness mechanics (thm:main, eq:sigma, eq:intro-sep): tent profile L^1 normalization on [-1, 1], completing-the-square identity (sigma_eta + sqrt(eta))^2 = z + eta, and zero-sum symmetric drift coupling over [1, 3] x [-3, 3].

- Verified 3 exact-Q stochastic-PDE suites confirming tent L^1 = 1 mass, regularized diffusion square identity, and positive L^2 separation under zero-sum drifts
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_eq_completing_square, symmetric_drift_separation_sq, and separation_box_area_twelve (ALL_ZERO_BAD)
