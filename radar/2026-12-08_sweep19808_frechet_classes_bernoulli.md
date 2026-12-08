# Sweep #19808 — Frechet Classes of High-Dimensional Bernoulli Distributions (`arXiv:2612.11479`, Cycle #1801)

- **Date:** 2026-12-08
- **Paper:** *Frechet Classes of High-Dimensional Bernoulli Distributions*, `arXiv:2612.11479` (`Combinatorial Probability & Polytope Geometry (math.PR, math.ST)`)
- **Contribution:** [#18312 — `contributions/2026-12-08_frechet_classes_bernoulli/NOTE.md`](../contributions/2026-12-08_frechet_classes_bernoulli/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19838` | **Verifier SHA-256:** `5c11d9d71ba0950d536212cd92d1c6bcd75d2fa41f42d479a69a630f9c40936b`
- **Verification:** **CLEAN PASS** — `python -W error verify_frechet_classes_bernoulli.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrechetClassesBernoulli.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q-RREF rank gap characterizations across comonotonic extreme supports in d=2,3,4, unique rational weight recovery, and non-extremality of full-support PMFs
- Formalized 20 Init-only Lean 4.36.0 theorems for rank-nullity extreme gaps, simplex convex mixture bounds, and Bernoulli moment monotonicity (ALL_ZERO_BAD)
