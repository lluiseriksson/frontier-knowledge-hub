# Sweep #23708 — Stability of the 3D Boussinesq equations with horizontal viscosity and one-directional thermal diffusion (`arXiv:2612.10408`, Cycle #2587)

- **Date:** 2026-12-09
- **Paper:** *Stability of the 3D Boussinesq equations with horizontal viscosity and one-directional thermal diffusion*, `arXiv:2612.10408` (`Stratified Fluid PDEs, 3D Boussinesq Equations & Anisotropic Dissipation (math.AP)`)
- **Contribution:** [#21477 — `contributions/2026-12-09_boussinesq_3d_horizontal_visc/NOTE.md`](../contributions/2026-12-09_boussinesq_3d_horizontal_visc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23613` | **Verifier SHA-256:** `cdc7f39add328a6364e16980232f52bc245a5eefb9b63b182df0ea11e86de57e`
- **Verification:** **CLEAN PASS** — `python -W error verify_boussinesq_3d_horizontal_visc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Boussinesq3dHorizontalVisc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hydrostatic trapezoidal balance, perturbation buoyancy energy cancellation, and Sobolev bracket checks
- Formalized 20 Init-only Lean 4.36.0 theorems including buoyancy_advection_cancel, hydrostatic_pressure_diff, and japanese_bracket_ge_one (ALL_ZERO_BAD)
