# Sweep #28362 — An extension of the Frank--Wolfe theorem (`arXiv:2612.08692`, Cycle #3236)

- **Date:** 2026-12-10
- **Paper:** *An extension of the Frank--Wolfe theorem*, `arXiv:2612.08692` (`Optimization and Control (math.OC)`)
- **Contribution:** [#25491 — `contributions/2026-12-10_frank_wolfe_poly_extension/NOTE.md`](../contributions/2026-12-10_frank_wolfe_poly_extension/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28267` | **Verifier SHA-256:** `b7f40ee51616349346a69ea08f7c48aea6808f4a5760d1ea677dcc8e7b50a827`
- **Verification:** **CLEAN PASS** — `python -W error verify_frank_wolfe_poly_extension.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrankWolfePolyExtension.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q polynomial optimization suites confirming quadratic+quartic convexity midpoint bound, directional additivity, and strict growth sequence [2, 5, 17, 65]
- Formalized 20 Init-only Lean 4.36.0 theorems including g_decomposition_additive, coercive_growth_strict, and midpoint_convexity_quartic (ALL_ZERO_BAD)
