# Sweep #27241 — Low Mach number limit for large-data solutions of the rotating compressible Navier--Stokes equations (`arXiv:2612.09324`, Cycle #3005)

- **Date:** 2026-12-10
- **Paper:** *Low Mach number limit for large-data solutions of the rotating compressible Navier--Stokes equations*, `arXiv:2612.09324` (`Analysis of PDEs & Rotating Fluid Mechanics (math.AP)`)
- **Contribution:** [#24520 — `contributions/2026-12-10_rotating_cns_low_mach/NOTE.md`](../contributions/2026-12-10_rotating_cns_low_mach/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27146` | **Verifier SHA-256:** `e3cb8931fd3596d4523460be8a61ee975b24e1f41fc2b3d15865e7420862cb55`
- **Verification:** **CLEAN PASS** — `python -W error verify_rotating_cns.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RotatingCNSLowMach.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3D Coriolis skew-pairing, Helmholtz orthogonal Pythagorean conservation, and Mach-Rossby parameter inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including coriolis_zero_work, coriolis_skew_bilinear, and helmholtz_pythagorean_3d (ALL_ZERO_BAD)
