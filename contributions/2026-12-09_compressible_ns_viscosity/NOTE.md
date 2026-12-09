# Non-uniqueness from the rest state for the compressible Navier-Stokes equations with classical viscosity (`arXiv:2612.10536`)

- **Cycle:** `#2545` | **Contrib:** `#21435` | **Sweep:** `#23666`
- **Opportunity ID:** `OPP-2026-12-09-23571`
- **Domain:** `Fluid PDEs, Compressible Navier-Stokes & Classical Viscosity (math.AP)`
- **Python Verifier (`-W error`):** [`verify_compressible_ns_viscosity.py`](./verify_compressible_ns_viscosity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90d00257e646856ed54b81fb898fcc60a56db84888e3a85e44e8a93647a6c33b`
- **Lean 4.36.0 Module:** [`lean/CompressibleNsViscosity.lean`](./lean/CompressibleNsViscosity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Stokes bulk viscosity condition lambda + 2*mu/d >= 0, density band [3/4, 5/4], kinetic energy |m|^2/(2rho)+(rho-1)^2 >= 0, and regularity indices.

- Verified 3 exact-Q classical viscosity bulk modulus, density band energy, and convex integration regularity index checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bulk_modulus_nonneg, stokes_critical_bulk_zero, and density_dev_nonneg (ALL_ZERO_BAD)
