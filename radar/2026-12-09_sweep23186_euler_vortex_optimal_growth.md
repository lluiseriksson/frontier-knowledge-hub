# Sweep #23186 — Colliding Euler vortex rings and optimal vorticity growth (`arXiv:2612.10609`, Cycle #2510)

- **Date:** 2026-12-09
- **Paper:** *Colliding Euler vortex rings and optimal vorticity growth*, `arXiv:2612.10609` (`3D Axisymmetric Euler Equations, Vortex Ring Stretching & Optimal Vorticity Growth (math.AP)`)
- **Contribution:** [#21015 — `contributions/2026-12-09_euler_vortex_optimal_growth/NOTE.md`](../contributions/2026-12-09_euler_vortex_optimal_growth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22712` | **Verifier SHA-256:** `5a77f870a921926b7e916b78dcd5821a02d1f0cac4b787e3abb3e4371f7d2c96`
- **Verification:** **CLEAN PASS** — `python -W error verify_euler_vortex_optimal_growth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EulerVortexOptimalGrowth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q vortex ring adiabatic scaling, signed odd-patch antisymmetry, and discrete finite-difference flux cancellation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_patch_antisymm, streamfunction_discrete_div_zero, and vorticity_power4_monotone (ALL_ZERO_BAD)
