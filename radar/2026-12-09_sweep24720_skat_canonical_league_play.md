# Sweep #24720 — Mixed Canonical League Play for Skat: A Network-Agnostic Policy Framework with a Search Player as Teacher, Examiner, and Benchmark (`arXiv:2612.10070`, Cycle #2709)

- **Date:** 2026-12-09
- **Paper:** *Mixed Canonical League Play for Skat: A Network-Agnostic Policy Framework with a Search Player as Teacher, Examiner, and Benchmark*, `arXiv:2612.10070` (`Artificial Intelligence & Game Theory, Search-Guided Policy Training for Skat (cs.AI)`)
- **Contribution:** [#22314 — `contributions/2026-12-09_skat_canonical_league_play/NOTE.md`](../contributions/2026-12-09_skat_canonical_league_play/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24625` | **Verifier SHA-256:** `0b02a875f67acde93fae877638cf81bb20c05ef7fa1f039244a9fc6db80437da`
- **Verification:** **CLEAN PASS** — `python -W error verify_skat_league.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SkatCanonicalLeaguePlay.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 60 trump score regimes, all 121 integer eye splits summing to 120, and exact R^2 = 34/37 residual identity
- Formalized 20 Init-only Lean 4.36.0 theorems including exact_one_winner_disjunction, zero_sum_threshold_margin_sum, and deck_total_from_four_suits_plus_jacks (ALL_ZERO_BAD)
