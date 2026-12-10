# Sweep #28867 — A BLO-type John-Nirenberg space and maximal functions (`arXiv:2612.08476`, Cycle #3296)

- **Date:** 2026-12-10
- **Paper:** *A BLO-type John-Nirenberg space and maximal functions*, `arXiv:2612.08476` (`Functional Analysis (math.FA)`)
- **Contribution:** [#25881 — `contributions/2026-12-10_blo_john_nirenberg/NOTE.md`](../contributions/2026-12-10_blo_john_nirenberg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28772` | **Verifier SHA-256:** `a49565d462ba69d2de38eef086de6acf042caba38d595b7dc71d6d624dc59cf1`
- **Verification:** **CLEAN PASS** — `python -W error verify_blo_john_nirenberg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BloJohnNirenberg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q harmonic/functional-analysis suites confirming median vs mean L1 oscillation 16/5 <= 18/5, BLO upper bound 8, and dyadic maximal domination
- Formalized 20 Init-only Lean 4.36.0 theorems including triangle_osc_shift, blo_oscillation_nonneg, and median_l1_dominates_mean (ALL_ZERO_BAD)
