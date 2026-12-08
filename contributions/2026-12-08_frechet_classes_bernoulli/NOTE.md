# Frechet Classes of High-Dimensional Bernoulli Distributions (`arXiv:2612.11479`)

- **Cycle:** `#1801` | **Contrib:** `#18312` | **Sweep:** `#19808`
- **Opportunity ID:** `OPP-2026-12-08-19838`
- **Domain:** `Combinatorial Probability & Polytope Geometry (math.PR, math.ST)`
- **Python Verifier (`-W error`):** [`verify_frechet_classes_bernoulli.py`](./verify_frechet_classes_bernoulli.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=5c11d9d71ba0950d536212cd92d1c6bcd75d2fa41f42d479a69a630f9c40936b`
- **Lean 4.36.0 Module:** [`lean/FrechetClassesBernoulli.lean`](./lean/FrechetClassesBernoulli.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes extreme points of high-dimensional Bernoulli Frechet polytopes via exact rank-deficiency dim ker((H_p)_S)=1 and augmented full-rank criterion rank(tilde H_S)=|S|.

- Verified exact Q-RREF rank gap characterizations across comonotonic extreme supports in d=2,3,4, unique rational weight recovery, and non-extremality of full-support PMFs
- Formalized 20 Init-only Lean 4.36.0 theorems for rank-nullity extreme gaps, simplex convex mixture bounds, and Bernoulli moment monotonicity (ALL_ZERO_BAD)
