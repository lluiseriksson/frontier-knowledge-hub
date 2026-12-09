# Mixed Canonical League Play for Skat: A Network-Agnostic Policy Framework with a Search Player as Teacher, Examiner, and Benchmark (`arXiv:2612.10070`)

- **Cycle:** `#2709` | **Contrib:** `#22314` | **Sweep:** `#24720`
- **Opportunity ID:** `OPP-2026-12-09-24625`
- **Domain:** `Artificial Intelligence & Game Theory, Search-Guided Policy Training for Skat (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_skat_league.py`](./verify_skat_league.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0b02a875f67acde93fae877638cf81bb20c05ef7fa1f039244a9fc6db80437da`
- **Lean 4.36.0 Module:** [`lean/SkatCanonicalLeaguePlay.lean`](./lean/SkatCanonicalLeaguePlay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Skat trump scoring b*(1+|Spitzen|+Schneider+Schwarz), 120-eye zero-sum threshold duality (61 vs 60), and R^2 <= 1 residual bound.

- Verified 3 exact-Q suites over 60 trump score regimes, all 121 integer eye splits summing to 120, and exact R^2 = 34/37 residual identity
- Formalized 20 Init-only Lean 4.36.0 theorems including exact_one_winner_disjunction, zero_sum_threshold_margin_sum, and deck_total_from_four_suits_plus_jacks (ALL_ZERO_BAD)
