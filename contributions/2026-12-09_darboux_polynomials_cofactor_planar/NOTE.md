# Prescribing the Cofactor: Computing Darboux Polynomials of Planar Polynomial Vector Fields from Local Data at the Singularities (`arXiv:2612.09890`)

- **Cycle:** `#2791` | **Contrib:** `#22811` | **Sweep:** `#25247`
- **Opportunity ID:** `OPP-2026-12-09-25152`
- **Domain:** `Dynamical Systems & Differential Algebra, Darboux Polynomials & Cofactors (math.DS)`
- **Python Verifier (`-W error`):** [`verify_darboux_cofactor.py`](./verify_darboux_cofactor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2c6b075842ba51574eb7dc3cbdb513af247ef750534ea233f3c823c60cf5e48f`
- **Lean 4.36.0 Module:** [`lean/DarbouxCofactorPlanar.lean`](./lean/DarbouxCofactorPlanar.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lotka-Volterra cofactor Leibniz additivity (D(xy)=1/6), Prelle-Singer divergence balance (47/36), and tropical weights rho_w=[2,4,6].

- Verified 3 exact bivariate polynomial suites covering Lotka-Volterra cofactor additivity, radial limit-cycle div(D)=47/36, and Newton-polytope tropical degrees [2,4,6]
- Formalized 20 Init-only Lean 4.36.0 theorems including darboux_leibniz_cofactor_add, darbouxDeriv_ham_vanish, and psFactorSum_cancel (ALL_ZERO_BAD)
