# Finite-time blow-up for axisymmetric Euler equations with swirl (`arXiv:2612.10322`)

- **Cycle:** `#2615` | **Contrib:** `#21850` | **Sweep:** `#24181`
- **Opportunity ID:** `OPP-2026-12-09-24086`
- **Domain:** `Analysis of PDEs, Axisymmetric Euler Blow-up (math.AP)`
- **Python Verifier (`-W error`):** [`verify_axis_euler_swirl_flux.py`](./verify_axis_euler_swirl_flux.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d7e64b03d36d822c21b2b23e538e1ee9243e7d58f96131114e2772b051075db3`
- **Lean 4.36.0 Module:** [`lean/AxisEulerSwirlFlux.lean`](./lean/AxisEulerSwirlFlux.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cylindrical basis {e_r,e_theta,e_z} orthonormality, axisymmetric divergence-free cancellation, centrifugal force Gamma^2/r^3>=0, and Lem.2.3 swirl margin.

- Verified 3 exact-Q cylindrical (3,4,5) frame orthogonality, axisymmetric divergence cancellation, and Lem.2.3 swirl positivity (9/8) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cyl_er_et_orthogonal, lem23_lower_bound, and radial_scale_monotone (ALL_ZERO_BAD)
