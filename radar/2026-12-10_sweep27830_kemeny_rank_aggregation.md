# Sweep #27830 — Proportional Rank Aggregation with Generalized Kemeny Utilities (`arXiv:2612.08922`, Cycle #3149)

- **Date:** 2026-12-10
- **Paper:** *Proportional Rank Aggregation with Generalized Kemeny Utilities*, `arXiv:2612.08922` (`Computer Science and Game Theory (cs.GT)`)
- **Contribution:** [#25039 — `contributions/2026-12-10_kemeny_rank_aggregation/NOTE.md`](../contributions/2026-12-10_kemeny_rank_aggregation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27735` | **Verifier SHA-256:** `1e911e3892e7da0b330160a31c58e0e08701bfac4347f7bc32e63850cffeb299`
- **Verification:** **CLEAN PASS** — `python -W error verify_kemeny_rank_aggregation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KemenyRankAggregation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rank-aggregation suites confirming S_4 generalized Kemeny duality, coalition budget cancellation (B_i/|X_i|)*(|X_i|/B_i)*b_i = b_i, and 0.6/0.4 welfare splits
- Formalized 20 Init-only Lean 4.36.0 theorems including utility_distance_duality, non_coalition_plus_coalition_cap, and proportional_coalition_quota (ALL_ZERO_BAD)
