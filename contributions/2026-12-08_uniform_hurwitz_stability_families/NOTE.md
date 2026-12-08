# Uniform Hurwitz Stability of Polynomial Families with Unbounded Coefficients (`arXiv:2612.11199`)

- **Cycle:** `#1890` | **Contrib:** `#18401` | **Sweep:** `#19897`
- **Opportunity ID:** `OPP-2026-12-08-19927`
- **Domain:** `Real & Complex Analysis / Control Polynomials (math.CA)`
- **Python Verifier (`-W error`):** [`verify_uniform_hurwitz_stability_families.py`](./verify_uniform_hurwitz_stability_families.py) — `CHECKS=66`, `OVERALL: ALL PASS`, `CERT_SHA256=f438628993cbbb2e71de92312fa93f15bb920e2b35fb1150072a934b2691b187`
- **Lean 4.36.0 Module:** [`lean/UniformHurwitzStabilityFamilies.lean`](./lean/UniformHurwitzStabilityFamilies.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes uniform Hurwitz stability of unbounded coefficient polynomial families via positive infima of Delta_{n-1}/Delta'_{n-1} and a_n/a_{n-1} with tight 2 delta^*/(n(n-1)) margin.

- Verified exact Q Hurwitz minor factorizations Delta_2 = 3*(1+M)*(2+M) on M in [1, 1000], pair-root ratio bounds c_0/c_1 >= delta/l, and uniform eps2 >= 2/5 margins
- Formalized 20 Init-only Lean 4.36.0 theorems for degree-3 minor factoring, pairwise vs single root dominance 2n <= n(n-1), and strict margin positivity (ALL_ZERO_BAD)
