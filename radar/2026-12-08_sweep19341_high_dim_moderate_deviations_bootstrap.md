# Sweep #19341 — High-Dimensional Moderate Deviations and Gaussian Bootstrap over Rectangles (`arXiv:2612.11551`, Cycle #1779)

- **Date:** 2026-12-08
- **Paper:** *High-Dimensional Moderate Deviations and Gaussian Bootstrap over Rectangles*, `arXiv:2612.11551` (`Mathematical Statistics & Probability (math.ST, math.PR)`)
- **Contribution:** [#17950 — `contributions/2026-12-08_high_dim_moderate_deviations_bootstrap/NOTE.md`](../contributions/2026-12-08_high_dim_moderate_deviations_bootstrap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19371` | **Verifier SHA-256:** `035f46b1fb620b23acdea4961d68f5deeb3c59e810db7e3594044a01221657c6`
- **Verification:** **CLEAN PASS** — `python -W error verify_high_dim_moderate_deviations_bootstrap.py` -> `CHECKS=99`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HighDimModerateDeviationsBootstrap.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified Lemma lem:root exact rational relative bound |s/p - 1| <= 16 eps via elementary geometric-sum factoring without calculus, plus sub-Weibull exponent identities for gamma >= 1
- Formalized 20 Init-only Lean 4.36.0 theorems covering sub-Weibull exponent doubling expH2 = 2*expEll, geometric sum lower envelopes, and Bernoulli tail inequalities (ALL_ZERO_BAD)
