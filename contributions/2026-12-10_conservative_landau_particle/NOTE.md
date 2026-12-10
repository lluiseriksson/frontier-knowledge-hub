# A Fast Conservative Stochastic Particle Method for the Free-Space Landau Equation (`arXiv:2612.09342`)

- **Cycle:** `#2993` | **Contrib:** `#24138` | **Sweep:** `#26784`
- **Opportunity ID:** `OPP-2026-12-10-26689`
- **Domain:** `Numerical Analysis & Plasma Physics (math.NA; physics.comp-ph; physics.plasm-ph)`
- **Python Verifier (`-W error`):** [`verify_conservative_landau.py`](./verify_conservative_landau.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=34bca7e7cdda9d024358bd2597e873c97783fa35878b7417e3a82d7bb56b4f7e`
- **Lean 4.36.0 Module:** [`ConservativeLandauParticle.lean`](./ConservativeLandauParticle.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Landau projection kernel nullspace M(u)*u = 0 and PSD eq:diff-adv, discrete collision matrix C(V) row-sum zero & Laplacian PSD prop:particle-consistency-conservation, and antisymmetric momentum conservation.

- Verified 3 exact-Q suites covering 3D Landau kernel nullspace/PSD, 3-particle C(V) Laplacian quadratic energy form, and drift momentum conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including landau_kernel_annihilates_u1, landau_kernel_2d_psd, and laplacian_two_particle_psd (ALL_ZERO_BAD)
