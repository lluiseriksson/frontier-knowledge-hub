# An elliptic beta integral on L(r,-1) x S^1 and its applications (`arXiv:2612.10671`)

- **Cycle:** `#2486` | **Contrib:** `#20991` | **Sweep:** `#23162`
- **Opportunity ID:** `OPP-2026-12-09-22688`
- **Domain:** `Elliptic Beta Integrals & Multiple Bernoulli B_{2,2} Symmetries (hep-th, math-ph)`
- **Python Verifier (`-W error`):** [`verify_elliptic_bernoulli_reflection.py`](./verify_elliptic_bernoulli_reflection.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=043b5711a562f2cf0428198853d19cfd29083bf5182cbd466160e7b899e48ac8`
- **Lean 4.36.0 Module:** [`lean/EllipticBernoulliReflection.lean`](./lean/EllipticBernoulliReflection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies double-period Bernoulli reflection B_{2,2}(w1+w2-y) = B_{2,2}(y), finite shift linearity 2y/w2 - 1, and period AM-GM positivity.

- Verified 3 exact-Q B_{2,2}(y; w1, w2) reflection & swap symmetry, unit-period shift difference, and gamma dual balancing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bern_quad_reflection, bern_quad_swap_params, and elliptic_base_am_gm (ALL_ZERO_BAD)
