# Fast and differentiable integrals over products of Bessel functions for cosmological inference with pylevin (`arXiv:2612.15473`)

- **Cycle:** `#3373` | **Contrib:** `#26308` | **Sweep:** `#29389`
- **Opportunity ID:** `OPP-2026-12-10-29294`
- **Domain:** `Cosmology and Nongalactic Astrophysics (astro-ph.CO); Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_levin_bessel_cosmology.py`](./verify_levin_bessel_cosmology.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6d88a8349785ba4696c8b712e1176962587dc354d0ec71a8f32b4fd93e8dbde3`
- **Lean 4.36.0 Module:** [`LevinBesselCosmology.lean`](./LevinBesselCosmology.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies fundamental Levin ODE boundary identity [p^T u]_1^3 = 4 (eq [2]), exact Simpson moments [2, 0, 2/3, 0] up to p = 3 (eq:weights, eq:rule), and spline hat partition-of-unity weight aggregation W_0 + W_1 = 2 (eq:sample_weights).

- Verified 3 exact-Q oscillatory-quadrature suites confirming Levin ODE boundary evaluation, cubic polynomial moment matching, and spline weight conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including collocation_ftc_boundary, spline_partition_unity_weights, and simpson_weight_sum_scale (ALL_ZERO_BAD)
