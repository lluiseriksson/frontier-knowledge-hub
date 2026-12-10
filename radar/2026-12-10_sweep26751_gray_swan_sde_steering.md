# Sweep #26751 — Test-time steering of AI models to out-of-distribution gray-swan extremes (`arXiv:2612.09432`, Cycle #2960)

- **Date:** 2026-12-10
- **Paper:** *Test-time steering of AI models to out-of-distribution gray-swan extremes*, `arXiv:2612.09432` (`Atmospheric Physics & Generative Steering (physics.ao-ph; cs.LG)`)
- **Contribution:** [#24105 — `contributions/2026-12-10_gray_swan_sde_steering/NOTE.md`](../contributions/2026-12-10_gray_swan_sde_steering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26656` | **Verifier SHA-256:** `26edc6fb80c421db00fe1866b6b32b4f2761622638516708f6bc20745e76f86c`
- **Verification:** **CLEAN PASS** — `python -W error verify_gray_swan_steering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraySwanSDESteering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering centered conditional-nudge orthogonality, Onsager-Machlup path action, and exact Hakim quadratic minimizers
- Formalized 20 Init-only Lean 4.36.0 theorems including residual_orthog_split_two, hakim_convexity_expansion, and hakim_minimizer_nonneg (ALL_ZERO_BAD)
