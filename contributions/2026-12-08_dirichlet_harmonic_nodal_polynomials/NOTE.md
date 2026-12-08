# Multiplicity of the second Dirichlet eigenvalue and the nodal line conjecture on simply connected plane domains (`arXiv:2612.11171`)

- **Cycle:** `#2250` | **Contrib:** `#19186` | **Sweep:** `#21147`
- **Opportunity ID:** `OPP-2026-12-08-21177`
- **Domain:** `Dirichlet Spectral Geometry & Payne Nodal Line Conjecture (math.AP, math.SP)`
- **Python Verifier (`-W error`):** [`verify_dirichlet_harmonic_nodal_polynomials.py`](./verify_dirichlet_harmonic_nodal_polynomials.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a9fcafa3ebc2f80998e0deb4c1ec358b612d840f09873d9a8f0488380b346366`
- **Lean 4.36.0 Module:** [`lean/DirichletHarmonicNodalPolynomials.lean`](./lean/DirichletHarmonicNodalPolynomials.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies leading harmonic Taylor polynomials P_k, Q_k (k=1..3), Cauchy-Riemann norm identities P_2^2 + Q_2^2 = r^4, and nodal axis symmetries.

- Verified 3 exact-Q harmonic expansion cases confirming P_k^2 + Q_k^2 = (x^2 + y^2)^k (k=2,3) and discrete Laplacian vanishing
- Formalized 20 Init-only Lean 4.36.0 theorems including harmP2_norm_eq_rad4, harmP2_scale, and harmP2_diag (ALL_ZERO_BAD)
