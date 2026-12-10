# Low Mach number limit for large-data solutions of the rotating compressible Navier--Stokes equations (`arXiv:2612.09324`)

- **Cycle:** `#3005` | **Contrib:** `#24520` | **Sweep:** `#27241`
- **Opportunity ID:** `OPP-2026-12-10-27146`
- **Domain:** `Analysis of PDEs & Rotating Fluid Mechanics (math.AP)`
- **Python Verifier (`-W error`):** [`verify_rotating_cns.py`](./verify_rotating_cns.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e3cb8931fd3596d4523460be8a61ee975b24e1f41fc2b3d15865e7420862cb55`
- **Lean 4.36.0 Module:** [`RotatingCNSLowMach.lean`](./RotatingCNSLowMach.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Coriolis zero-work (e_3 x u) . u = 0 and skew-symmetry, Helmholtz-Leray orthogonal decomposition ||Pu + Qu||^2 = ||Pu||^2 + ||Qu||^2, and Fujii-Watanabe parameter regime eps * |Omega| <= c_0 eq:FW-parameter-range.

- Verified 3 exact-Q suites covering 3D Coriolis skew-pairing, Helmholtz orthogonal Pythagorean conservation, and Mach-Rossby parameter inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including coriolis_zero_work, coriolis_skew_bilinear, and helmholtz_pythagorean_3d (ALL_ZERO_BAD)
