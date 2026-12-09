# Sweep #23711 — Viscous Asymptotic Profiles and Global Dynamics of Piston-Driven Spherical Shocks (`arXiv:2612.10397`, Cycle #2590)

- **Date:** 2026-12-09
- **Paper:** *Viscous Asymptotic Profiles and Global Dynamics of Piston-Driven Spherical Shocks*, `arXiv:2612.10397` (`Compressible Navier-Stokes, Spherical Shocks & Viscous Asymptotics (math.AP)`)
- **Contribution:** [#21480 — `contributions/2026-12-09_spherical_piston_viscous_shock/NOTE.md`](../contributions/2026-12-09_spherical_piston_viscous_shock/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23616` | **Verifier SHA-256:** `18f98d6fd76220cdb1aa3ef18c20fc3eb76ce2447c730345afe84dbd72354669`
- **Verification:** **CLEAN PASS** — `python -W error verify_spherical_piston_viscous_shock.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SphericalPistonViscousShock.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q compressible viscosity relation, kinetic/internal energy, and self-similar Mach scale checks
- Formalized 20 Init-only Lean 4.36.0 theorems including long_visc_from_bulk_pos, stokes_bulk_zero_when_2mu_3lam, and total_energy_nonneg (ALL_ZERO_BAD)
