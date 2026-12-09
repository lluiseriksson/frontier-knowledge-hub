# Shadow and massive particle deflection by Bocharova-Bronnikov-Melnikov-Bekenstein black holes (`arXiv:2612.10701`)

- **Cycle:** `#2470` | **Contrib:** `#20975` | **Sweep:** `#23146`
- **Opportunity ID:** `OPP-2026-12-09-22672`
- **Domain:** `BBMB Conformal Scalar Black Holes & Jacobi Optical Metric (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_bbmb_jacobi_metric_bounds.py`](./verify_bbmb_jacobi_metric_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7dfcb55989db25fa56ad4b8b27c210b55ca242753387cdeff6b26a1bfa8c2d5e`
- **Lean 4.36.0 Module:** [`lean/BbmbJacobiMetricBounds.lean`](./lean/BbmbJacobiMetricBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies BBMB lapse factor A(r) = (1 - M/r)^2 in [0,1], Jacobi prefactor E^2 - m^2 A(r) >= 0 outside horizon, and monotone scalar tail.

- Verified 3 exact-Q BBMB horizon/lapse reciprocal A*B=1, massive Jacobi prefactor positivity, and monotone scalar envelope checks
- Formalized 20 Init-only Lean 4.36.0 theorems including lapse_le_r_sq, jacobi_nonneg, and photon_sphere_outside_horizon (ALL_ZERO_BAD)
