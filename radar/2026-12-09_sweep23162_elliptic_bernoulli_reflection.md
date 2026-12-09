# Sweep #23162 — An elliptic beta integral on L(r,-1) x S^1 and its applications (`arXiv:2612.10671`, Cycle #2486)

- **Date:** 2026-12-09
- **Paper:** *An elliptic beta integral on L(r,-1) x S^1 and its applications*, `arXiv:2612.10671` (`Elliptic Beta Integrals & Multiple Bernoulli B_{2,2} Symmetries (hep-th, math-ph)`)
- **Contribution:** [#20991 — `contributions/2026-12-09_elliptic_bernoulli_reflection/NOTE.md`](../contributions/2026-12-09_elliptic_bernoulli_reflection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22688` | **Verifier SHA-256:** `043b5711a562f2cf0428198853d19cfd29083bf5182cbd466160e7b899e48ac8`
- **Verification:** **CLEAN PASS** — `python -W error verify_elliptic_bernoulli_reflection.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EllipticBernoulliReflection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q B_{2,2}(y; w1, w2) reflection & swap symmetry, unit-period shift difference, and gamma dual balancing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bern_quad_reflection, bern_quad_swap_params, and elliptic_base_am_gm (ALL_ZERO_BAD)
