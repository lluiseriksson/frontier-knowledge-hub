# Sweep #24716 — The Stability and Uniqueness of the Power-Law Vortex (`arXiv:2612.10078`, Cycle #2705)

- **Date:** 2026-12-09
- **Paper:** *The Stability and Uniqueness of the Power-Law Vortex*, `arXiv:2612.10078` (`Analysis of PDEs & Functional Analysis, Power-Law Vortex Stability (math.AP, math.FA)`)
- **Contribution:** [#22310 — `contributions/2026-12-09_power_law_vortex_stability/NOTE.md`](../contributions/2026-12-09_power_law_vortex_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24621` | **Verifier SHA-256:** `b6bb6f33057e2dbb7f702f1b90e9ebb40455ed4eeb4bb233a55cb16130386975`
- **Verification:** **CLEAN PASS** — `python -W error verify_power_law_vortex.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PowerLawVortexStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 4 vortex parameter triples, 45 self-similar log-derivative PDE balances, and 108 azimuthal barrier separations
- Formalized 20 Init-only Lean 4.36.0 theorems including paramA_le_square, cleared_bc_shift_identity, and angular_barrier_strict_m3 (ALL_ZERO_BAD)
