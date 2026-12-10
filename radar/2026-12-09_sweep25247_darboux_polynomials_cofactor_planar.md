# Sweep #25247 — Prescribing the Cofactor: Computing Darboux Polynomials of Planar Polynomial Vector Fields from Local Data at the Singularities (`arXiv:2612.09890`, Cycle #2791)

- **Date:** 2026-12-09
- **Paper:** *Prescribing the Cofactor: Computing Darboux Polynomials of Planar Polynomial Vector Fields from Local Data at the Singularities*, `arXiv:2612.09890` (`Dynamical Systems & Differential Algebra, Darboux Polynomials & Cofactors (math.DS)`)
- **Contribution:** [#22811 — `contributions/2026-12-09_darboux_polynomials_cofactor_planar/NOTE.md`](../contributions/2026-12-09_darboux_polynomials_cofactor_planar/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25152` | **Verifier SHA-256:** `2c6b075842ba51574eb7dc3cbdb513af247ef750534ea233f3c823c60cf5e48f`
- **Verification:** **CLEAN PASS** — `python -W error verify_darboux_cofactor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DarbouxCofactorPlanar.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact bivariate polynomial suites covering Lotka-Volterra cofactor additivity, radial limit-cycle div(D)=47/36, and Newton-polytope tropical degrees [2,4,6]
- Formalized 20 Init-only Lean 4.36.0 theorems including darboux_leibniz_cofactor_add, darbouxDeriv_ham_vanish, and psFactorSum_cancel (ALL_ZERO_BAD)
