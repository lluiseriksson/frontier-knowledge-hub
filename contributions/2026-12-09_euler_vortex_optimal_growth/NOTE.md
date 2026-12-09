# Colliding Euler vortex rings and optimal vorticity growth (`arXiv:2612.10609`)

- **Cycle:** `#2510` | **Contrib:** `#21015` | **Sweep:** `#23186`
- **Opportunity ID:** `OPP-2026-12-09-22712`
- **Domain:** `3D Axisymmetric Euler Equations, Vortex Ring Stretching & Optimal Vorticity Growth (math.AP)`
- **Python Verifier (`-W error`):** [`verify_euler_vortex_optimal_growth.py`](./verify_euler_vortex_optimal_growth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5a77f870a921926b7e916b78dcd5821a02d1f0cac4b787e3abb3e4371f7d2c96`
- **Lean 4.36.0 Module:** [`lean/EulerVortexOptimalGrowth.lean`](./lean/EulerVortexOptimalGrowth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies axisymmetric impulse scaling r^2*delta = 1, odd vortex-patch antisymmetry q(r,-z) = -q(r,z), and exact discrete streamfunction divergence = 0.

- Verified 3 exact-Q vortex ring adiabatic scaling, signed odd-patch antisymmetry, and discrete finite-difference flux cancellation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_patch_antisymm, streamfunction_discrete_div_zero, and vorticity_power4_monotone (ALL_ZERO_BAD)
