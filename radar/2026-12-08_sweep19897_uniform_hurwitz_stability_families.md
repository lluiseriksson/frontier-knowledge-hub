# Sweep #19897 — Uniform Hurwitz Stability of Polynomial Families with Unbounded Coefficients (`arXiv:2612.11199`, Cycle #1890)

- **Date:** 2026-12-08
- **Paper:** *Uniform Hurwitz Stability of Polynomial Families with Unbounded Coefficients*, `arXiv:2612.11199` (`Real & Complex Analysis / Control Polynomials (math.CA)`)
- **Contribution:** [#18401 — `contributions/2026-12-08_uniform_hurwitz_stability_families/NOTE.md`](../contributions/2026-12-08_uniform_hurwitz_stability_families/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19927` | **Verifier SHA-256:** `f438628993cbbb2e71de92312fa93f15bb920e2b35fb1150072a934b2691b187`
- **Verification:** **CLEAN PASS** — `python -W error verify_uniform_hurwitz_stability_families.py` -> `CHECKS=66`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UniformHurwitzStabilityFamilies.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Hurwitz minor factorizations Delta_2 = 3*(1+M)*(2+M) on M in [1, 1000], pair-root ratio bounds c_0/c_1 >= delta/l, and uniform eps2 >= 2/5 margins
- Formalized 20 Init-only Lean 4.36.0 theorems for degree-3 minor factoring, pairwise vs single root dominance 2n <= n(n-1), and strict margin positivity (ALL_ZERO_BAD)
