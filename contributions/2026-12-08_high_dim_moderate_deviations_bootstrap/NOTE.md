# High-Dimensional Moderate Deviations and Gaussian Bootstrap over Rectangles (`arXiv:2612.11551`)

- **Cycle:** `#1779` | **Contrib:** `#17950` | **Sweep:** `#19341`
- **Opportunity ID:** `OPP-2026-12-08-19371`
- **Domain:** `Mathematical Statistics & Probability (math.ST, math.PR)`
- **Python Verifier (`-W error`):** [`verify_high_dim_moderate_deviations_bootstrap.py`](./verify_high_dim_moderate_deviations_bootstrap.py) — `CHECKS=99`, `OVERALL: ALL PASS`, `CERT_SHA256=035f46b1fb620b23acdea4961d68f5deeb3c59e810db7e3594044a01221657c6`
- **Lean 4.36.0 Module:** [`lean/HighDimModerateDeviationsBootstrap.lean`](./lean/HighDimModerateDeviationsBootstrap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives dimension-free relative rectangle deviation bounds up to o(n^{1/6}) via a 16-eps replication root lemma and sharp sub-Weibull psi_gamma rates.

- Verified Lemma lem:root exact rational relative bound |s/p - 1| <= 16 eps via elementary geometric-sum factoring without calculus, plus sub-Weibull exponent identities for gamma >= 1
- Formalized 20 Init-only Lean 4.36.0 theorems covering sub-Weibull exponent doubling expH2 = 2*expEll, geometric sum lower envelopes, and Bernoulli tail inequalities (ALL_ZERO_BAD)
