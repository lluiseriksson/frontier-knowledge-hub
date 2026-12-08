# Towards unification of our understanding of scaling in plasmas: the modified Iroshnikov-Kraichnan model (`arXiv:2612.11571`)

- **Cycle:** `#1989` | **Contrib:** `#18500` | **Sweep:** `#19996`
- **Opportunity ID:** `OPP-2026-12-08-20026`
- **Domain:** `Plasma Turbulence & Magnetohydrodynamics (physics.plasm-ph)`
- **Python Verifier (`-W error`):** [`verify_elsasser_plasma_scaling.py`](./verify_elsasser_plasma_scaling.py) — `CHECKS=30`, `OVERALL: ALL PASS`, `CERT_SHA256=2653c2328b41f7ad69fc76b6bceedb90fdcaec8059d3c55c085d1d84a82b8795`
- **Lean 4.36.0 Module:** [`lean/ElsasserPlasmaScaling.lean`](./lean/ElsasserPlasmaScaling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes Elsasser MHD energy doubling ||w||^2 + ||z||^2 = 2(||u||^2 + ||b||^2), cross-helicity 4(u.b), and diffusivity factorization (s+nu p^2)(s+eta p^2).

- Verified 30 exact-Q Elsasser transformations, block-Pauli/projector algebra, diffusivity eigenvalues {nu, eta}, and propagator factorizations
- Formalized 20 Init-only Lean 4.36.0 theorems including elsasser_energy_doubled, elsasser_cross_helicity, and diffusivity_det_factor (ALL_ZERO_BAD)
