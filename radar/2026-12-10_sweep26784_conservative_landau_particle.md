# Sweep #26784 — A Fast Conservative Stochastic Particle Method for the Free-Space Landau Equation (`arXiv:2612.09342`, Cycle #2993)

- **Date:** 2026-12-10
- **Paper:** *A Fast Conservative Stochastic Particle Method for the Free-Space Landau Equation*, `arXiv:2612.09342` (`Numerical Analysis & Plasma Physics (math.NA; physics.comp-ph; physics.plasm-ph)`)
- **Contribution:** [#24138 — `contributions/2026-12-10_conservative_landau_particle/NOTE.md`](../contributions/2026-12-10_conservative_landau_particle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26689` | **Verifier SHA-256:** `34bca7e7cdda9d024358bd2597e873c97783fa35878b7417e3a82d7bb56b4f7e`
- **Verification:** **CLEAN PASS** — `python -W error verify_conservative_landau.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConservativeLandauParticle.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3D Landau kernel nullspace/PSD, 3-particle C(V) Laplacian quadratic energy form, and drift momentum conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including landau_kernel_annihilates_u1, landau_kernel_2d_psd, and laplacian_two_particle_psd (ALL_ZERO_BAD)
