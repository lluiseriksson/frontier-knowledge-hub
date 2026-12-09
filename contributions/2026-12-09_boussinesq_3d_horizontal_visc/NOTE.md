# Stability of the 3D Boussinesq equations with horizontal viscosity and one-directional thermal diffusion (`arXiv:2612.10408`)

- **Cycle:** `#2587` | **Contrib:** `#21477` | **Sweep:** `#23708`
- **Opportunity ID:** `OPP-2026-12-09-23613`
- **Domain:** `Stratified Fluid PDEs, 3D Boussinesq Equations & Anisotropic Dissipation (math.AP)`
- **Python Verifier (`-W error`):** [`verify_boussinesq_3d_horizontal_visc.py`](./verify_boussinesq_3d_horizontal_visc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cdc7f39add328a6364e16980232f52bc245a5eefb9b63b182df0ea11e86de57e`
- **Lean 4.36.0 Module:** [`lean/Boussinesq3dHorizontalVisc.lean`](./lean/Boussinesq3dHorizontalVisc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hydrostatic equilibrium P_he = x_3^2/2 balance, exact buoyancy-advection cancellation <theta,u3> - <u3,theta> = 0, and <z>^2 >= 1.

- Verified 3 exact-Q hydrostatic trapezoidal balance, perturbation buoyancy energy cancellation, and Sobolev bracket checks
- Formalized 20 Init-only Lean 4.36.0 theorems including buoyancy_advection_cancel, hydrostatic_pressure_diff, and japanese_bracket_ge_one (ALL_ZERO_BAD)
