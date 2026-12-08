# Positive Roots of Fewnomial Systems: Unified Lower and Upper Bounds, and a Sharp Bivariate Five-Nomial Bound (`arXiv:2612.11382`)

- **Cycle:** `#1839` | **Contrib:** `#18350` | **Sweep:** `#19846`
- **Opportunity ID:** `OPP-2026-12-08-19876`
- **Domain:** `Real Algebraic Geometry & Fewnomials (math.AC, math.AG)`
- **Python Verifier (`-W error`):** [`verify_positive_roots_fewnomial_systems.py`](./verify_positive_roots_fewnomial_systems.py) — `CHECKS=49`, `OVERALL: ALL PASS`, `CERT_SHA256=3221feaaa1c6478f11d32611a94d6c25ed468a6ae7c8b545e883fb163ec1af53`
- **Lean 4.36.0 Module:** [`lean/PositiveRootsFewnomialSystems.lean`](./lean/PositiveRootsFewnomialSystems.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves sharp bivariate five-nomial bound N_Z(2,5) = N_Q(2,5) = N_R(2,5) = 8, binomial lower bound binom(n+d,n), and unified upper bound (3/2) 2^{C(d,2)} n^d.

- Verified exact binomial <= (3/2) 2^{C(d,2)} n^d inequality across n in [2..7], d in [0..6], exact sharpness at (2,1)=3, five-nomial bound 6 < 8 <= 12, and Gale orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems for bivariate five-nomial containment (6 < 8 <= 12), tightness at (n,d)=(2,1), and support monotonicity (ALL_ZERO_BAD)
