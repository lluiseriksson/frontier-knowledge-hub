# Sweep #28299 — Maximum diversity of intersecting families (`arXiv:2612.08871`, Cycle #3173)

- **Date:** 2026-12-10
- **Paper:** *Maximum diversity of intersecting families*, `arXiv:2612.08871` (`Combinatorics (math.CO)`)
- **Contribution:** [#25428 — `contributions/2026-12-10_intersecting_diversity_ekr/NOTE.md`](../contributions/2026-12-10_intersecting_diversity_ekr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28204` | **Verifier SHA-256:** `b8dc719212548aa0679246b42053baadb3875a1359cac94fbed5f54766e90f28`
- **Verification:** **CLEAN PASS** — `python -W error verify_intersecting_diversity_ekr.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IntersectingDiversityEkr.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact extremal-combinatorics suites confirming exact diversity gamma(F) = C(9, 1) = 9 for n=12, k=3, Pascal subtraction, and sharp helper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including three_core_pigeonhole_intersect, diversity_n_ge_4k_pos, and wh_minus_wl_nonneg (ALL_ZERO_BAD)
