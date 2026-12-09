# Sweep #23666 — Non-uniqueness from the rest state for the compressible Navier-Stokes equations with classical viscosity (`arXiv:2612.10536`, Cycle #2545)

- **Date:** 2026-12-09
- **Paper:** *Non-uniqueness from the rest state for the compressible Navier-Stokes equations with classical viscosity*, `arXiv:2612.10536` (`Fluid PDEs, Compressible Navier-Stokes & Classical Viscosity (math.AP)`)
- **Contribution:** [#21435 — `contributions/2026-12-09_compressible_ns_viscosity/NOTE.md`](../contributions/2026-12-09_compressible_ns_viscosity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23571` | **Verifier SHA-256:** `90d00257e646856ed54b81fb898fcc60a56db84888e3a85e44e8a93647a6c33b`
- **Verification:** **CLEAN PASS** — `python -W error verify_compressible_ns_viscosity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CompressibleNsViscosity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q classical viscosity bulk modulus, density band energy, and convex integration regularity index checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bulk_modulus_nonneg, stokes_critical_bulk_zero, and density_dev_nonneg (ALL_ZERO_BAD)
