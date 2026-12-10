# An elliptic-blending Reynolds-stress model with a regular wall-vanishing scale variable (`arXiv:2612.09393`)

- **Cycle:** `#2971` | **Contrib:** `#24116` | **Sweep:** `#26762`
- **Opportunity ID:** `OPP-2026-12-10-26667`
- **Domain:** `Fluid Dynamics & Turbulence Modeling (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_elliptic_blending_rsm.py`](./verify_elliptic_blending_rsm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3552c4aaa1563c274b15c82c977148d50fc0ab1fe69cd12805cec9eb2c9440e1`
- **Lean 4.36.0 Module:** [`EllipticBlendingRSM.lean`](./EllipticBlendingRSM.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies traceless Reynolds-stress anisotropy b_{ij} = R_{ij}/(2k) - (1/3)delta_{ij}, cubic elliptic-blending convex bounds eq:blend, and Cauchy-Euler near-wall asymptotic solutions R_{11} ~ y^2, R_{22} ~ y^4 eq:euler_cauchy.

- Verified 3 exact-Q suites covering 3x3 anisotropy tr(b)=0 and II_b >= 0, cubic alpha^3 blending envelopes, and exact Cauchy-Euler sublayer monomials
- Formalized 20 Init-only Lean 4.36.0 theorems including anisotropy_trace_zero, blending_convex_lower, and euler_cauchy_r22_identity (ALL_ZERO_BAD)
