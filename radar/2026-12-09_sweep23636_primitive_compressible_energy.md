# Sweep #23636 — Existence of Weak Solutions to the Three Dimensional Compressible Primitive Equations (`arXiv:2612.10598`, Cycle #2515)

- **Date:** 2026-12-09
- **Paper:** *Existence of Weak Solutions to the Three Dimensional Compressible Primitive Equations*, `arXiv:2612.10598` (`3D Compressible Primitive Equations, Barotropic Pressure & Viscous Dissipation (math.AP)`)
- **Contribution:** [#21405 — `contributions/2026-12-09_primitive_compressible_energy/NOTE.md`](../contributions/2026-12-09_primitive_compressible_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23541` | **Verifier SHA-256:** `3c070fe58c28d7739e44c74e73cf7cf037fa9e17daaf73f8e4f4cdd1d0921052`
- **Verification:** **CLEAN PASS** — `python -W error verify_primitive_compressible_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrimitiveCompressibleEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q barotropic energy, viscous divergence inequality, and discrete periodic continuity flux checks
- Formalized 20 Init-only Lean 4.36.0 theorems including periodic_flux_ring_sum_three, div_sq_upper_bound, and coriolis_work_vanishes (ALL_ZERO_BAD)
