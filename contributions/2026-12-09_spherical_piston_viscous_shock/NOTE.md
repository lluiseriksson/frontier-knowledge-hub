# Viscous Asymptotic Profiles and Global Dynamics of Piston-Driven Spherical Shocks (`arXiv:2612.10397`)

- **Cycle:** `#2590` | **Contrib:** `#21480` | **Sweep:** `#23711`
- **Opportunity ID:** `OPP-2026-12-09-23616`
- **Domain:** `Compressible Navier-Stokes, Spherical Shocks & Viscous Asymptotics (math.AP)`
- **Python Verifier (`-W error`):** [`verify_spherical_piston_viscous_shock.py`](./verify_spherical_piston_viscous_shock.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=18f98d6fd76220cdb1aa3ef18c20fc3eb76ce2447c730345afe84dbd72354669`
- **Lean 4.36.0 Module:** [`lean/SphericalPistonViscousShock.lean`](./lean/SphericalPistonViscousShock.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies compressible viscosity inequalities 2*mu+3*lambda>=0 and nu=2*mu+lambda>0, positive specific total energy, and self-similar piston scaling.

- Verified 3 exact-Q compressible viscosity relation, kinetic/internal energy, and self-similar Mach scale checks
- Formalized 20 Init-only Lean 4.36.0 theorems including long_visc_from_bulk_pos, stokes_bulk_zero_when_2mu_3lam, and total_energy_nonneg (ALL_ZERO_BAD)
