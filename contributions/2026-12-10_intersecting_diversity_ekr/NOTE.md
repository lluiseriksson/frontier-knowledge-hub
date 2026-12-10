# Maximum diversity of intersecting families (`arXiv:2612.08871`)

- **Cycle:** `#3173` | **Contrib:** `#25428` | **Sweep:** `#28299`
- **Opportunity ID:** `OPP-2026-12-10-28204`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_intersecting_diversity_ekr.py`](./verify_intersecting_diversity_ekr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b8dc719212548aa0679246b42053baadb3875a1359cac94fbed5f54766e90f28`
- **Lean 4.36.0 Module:** [`IntersectingDiversityEkr.lean`](./IntersectingDiversityEkr.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive intersecting 3-core family diversity gamma(F) == C(n-3, k-2) for n >= 4*k thm:main, normalized threshold L_t eq:1, and polynomial inequalities w_H >= w_L > 16 eq:M.

- Verified 3 exact extremal-combinatorics suites confirming exact diversity gamma(F) = C(9, 1) = 9 for n=12, k=3, Pascal subtraction, and sharp helper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including three_core_pigeonhole_intersect, diversity_n_ge_4k_pos, and wh_minus_wl_nonneg (ALL_ZERO_BAD)
