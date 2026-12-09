# Sweep #24181 — Finite-time blow-up for axisymmetric Euler equations with swirl (`arXiv:2612.10322`, Cycle #2615)

- **Date:** 2026-12-09
- **Paper:** *Finite-time blow-up for axisymmetric Euler equations with swirl*, `arXiv:2612.10322` (`Analysis of PDEs, Axisymmetric Euler Blow-up (math.AP)`)
- **Contribution:** [#21850 — `contributions/2026-12-09_axis_euler_swirl_flux/NOTE.md`](../contributions/2026-12-09_axis_euler_swirl_flux/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24086` | **Verifier SHA-256:** `d7e64b03d36d822c21b2b23e538e1ee9243e7d58f96131114e2772b051075db3`
- **Verification:** **CLEAN PASS** — `python -W error verify_axis_euler_swirl_flux.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AxisEulerSwirlFlux.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cylindrical (3,4,5) frame orthogonality, axisymmetric divergence cancellation, and Lem.2.3 swirl positivity (9/8) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cyl_er_et_orthogonal, lem23_lower_bound, and radial_scale_monotone (ALL_ZERO_BAD)
