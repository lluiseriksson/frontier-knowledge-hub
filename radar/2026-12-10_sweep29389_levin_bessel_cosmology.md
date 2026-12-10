# Sweep #29389 — Fast and differentiable integrals over products of Bessel functions for cosmological inference with pylevin (`arXiv:2612.15473`, Cycle #3373)

- **Date:** 2026-12-10
- **Paper:** *Fast and differentiable integrals over products of Bessel functions for cosmological inference with pylevin*, `arXiv:2612.15473` (`Cosmology and Nongalactic Astrophysics (astro-ph.CO); Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#26308 — `contributions/2026-12-10_levin_bessel_cosmology/NOTE.md`](../contributions/2026-12-10_levin_bessel_cosmology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29294` | **Verifier SHA-256:** `6d88a8349785ba4696c8b712e1176962587dc354d0ec71a8f32b4fd93e8dbde3`
- **Verification:** **CLEAN PASS** — `python -W error verify_levin_bessel_cosmology.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LevinBesselCosmology.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q oscillatory-quadrature suites confirming Levin ODE boundary evaluation, cubic polynomial moment matching, and spline weight conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including collocation_ftc_boundary, spline_partition_unity_weights, and simpson_weight_sum_scale (ALL_ZERO_BAD)
