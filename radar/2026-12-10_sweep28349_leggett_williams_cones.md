# Sweep #28349 — On the choice of Leggett-Williams functionals for localization of solutions (`arXiv:2612.08731`, Cycle #3223)

- **Date:** 2026-12-10
- **Paper:** *On the choice of Leggett-Williams functionals for localization of solutions*, `arXiv:2612.08731` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25478 — `contributions/2026-12-10_leggett_williams_cones/NOTE.md`](../contributions/2026-12-10_leggett_williams_cones/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28254` | **Verifier SHA-256:** `daf487f95e6c600acc37e7ddaed172e773e36b65443c9c29ba9f176b2fb34acb`
- **Verification:** **CLEAN PASS** — `python -W error verify_leggett_williams_cones.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LeggettWilliamsCones.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Banach-cone suites confirming exact Lagrange sum-of-squares Holder gap, discrete Jensen inequality, and coercivity annulus separation
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_weight_cauchy_schwarz, product_cone_annulus_nonneg, and concave_functional_monotone (ALL_ZERO_BAD)
