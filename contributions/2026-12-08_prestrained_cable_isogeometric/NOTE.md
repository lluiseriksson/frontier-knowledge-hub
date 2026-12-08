# A hyperelastic isogeometric formulation for prestrained cables: Application to chordae tendineae in heart valve dynamics (`arXiv:2612.11593`)

- **Cycle:** `#1999` | **Contrib:** `#18510` | **Sweep:** `#20006`
- **Opportunity ID:** `OPP-2026-12-08-20036`
- **Domain:** `Computational Biomechanics & Isogeometric Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_prestrained_cable_isogeometric.py`](./verify_prestrained_cable_isogeometric.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=a1ec126c2b334a386cf6e8ca3a8ca7e2bc132bd7388f22d4ce8f9776e35f6962`
- **Lean 4.36.0 Module:** [`lean/PrestrainedCableIsogeometric.lean`](./lean/PrestrainedCableIsogeometric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies uniaxial Green-Lagrange stretch relation lam^2 = 1 + 2 g0^{-1} E_11, incompressible J = lam*lam2^2 = 1, and Neo-Hookean surplus (lam-1)^2(lam+2)/lam >= 0.

- Verified 10 exact-Q isochoric invariant cubic factorizations, 3D fiber metric variations, and positive geometric stiffness expansions
- Formalized 20 Init-only Lean 4.36.0 theorems including neoHookean_cubic_expand, neoHookeanSurplusNum_nonneg, and geomStiffIntegrand_nonneg (ALL_ZERO_BAD)
