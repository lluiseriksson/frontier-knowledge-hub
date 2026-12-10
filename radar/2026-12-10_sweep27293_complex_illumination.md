# Sweep #27293 — Counterexamples to the Complex Illumination Conjectures (`arXiv:2612.09159`, Cycle #3057)

- **Date:** 2026-12-10
- **Paper:** *Counterexamples to the Complex Illumination Conjectures*, `arXiv:2612.09159` (`Metric Geometry (math.MG)`)
- **Contribution:** [#24572 — `contributions/2026-12-10_complex_illumination/NOTE.md`](../contributions/2026-12-10_complex_illumination/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27198` | **Verifier SHA-256:** `9ec6c70ba571f79d56976e7a6fed98f12a32bf866feef2eda058a91a5a5a3cc2`
- **Verification:** **CLEAN PASS** — `python -W error verify_complex_illumination.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ComplexIllumination.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over Z[omega] and product illumination ratios confirming ill*(K) = 9/2, mu <= 2/9 arc bound, and product formula for m = 1..5
- Formalized 20 Init-only Lean 4.36.0 theorems including eisenstein_norm_identity, eisenstein_norm_nonneg, and product_ill_star_multiplicative (ALL_ZERO_BAD)
