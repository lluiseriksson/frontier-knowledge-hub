# Existence of Weak Solutions to the Three Dimensional Compressible Primitive Equations (`arXiv:2612.10598`)

- **Cycle:** `#2515` | **Contrib:** `#21405` | **Sweep:** `#23636`
- **Opportunity ID:** `OPP-2026-12-09-23541`
- **Domain:** `3D Compressible Primitive Equations, Barotropic Pressure & Viscous Dissipation (math.AP)`
- **Python Verifier (`-W error`):** [`verify_primitive_compressible_energy.py`](./verify_primitive_compressible_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3c070fe58c28d7739e44c74e73cf7cf037fa9e17daaf73f8e4f4cdd1d0921052`
- **Lean 4.36.0 Module:** [`lean/PrimitiveCompressibleEnergy.lean`](./lean/PrimitiveCompressibleEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies barotropic kinetic/internal energy sum, viscous divergence coercivity, and exact T^2 periodic mass-flux conservation.

- Verified 3 exact-Q barotropic energy, viscous divergence inequality, and discrete periodic continuity flux checks
- Formalized 20 Init-only Lean 4.36.0 theorems including periodic_flux_ring_sum_three, div_sq_upper_bound, and coriolis_work_vanishes (ALL_ZERO_BAD)
