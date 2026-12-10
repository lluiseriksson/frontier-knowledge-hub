# Proportional Rank Aggregation with Generalized Kemeny Utilities (`arXiv:2612.08922`)

- **Cycle:** `#3149` | **Contrib:** `#25039` | **Sweep:** `#27830`
- **Opportunity ID:** `OPP-2026-12-10-27735`
- **Domain:** `Computer Science and Game Theory (cs.GT)`
- **Python Verifier (`-W error`):** [`verify_kemeny_rank_aggregation.py`](./verify_kemeny_rank_aggregation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1e911e3892e7da0b330160a31c58e0e08701bfac4347f7bc32e63850cffeb299`
- **Lean 4.36.0 Module:** [`KemenyRankAggregation.lean`](./KemenyRankAggregation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies generalized Kemeny utility-distance duality u_K^lambda + d_K^lambda = max(u_K^lambda) across S_4, pair-priceability budget conservation lem:PPimpliesSPJR, and PSE balance ratios.

- Verified 3 exact-Q rank-aggregation suites confirming S_4 generalized Kemeny duality, coalition budget cancellation (B_i/|X_i|)*(|X_i|/B_i)*b_i = b_i, and 0.6/0.4 welfare splits
- Formalized 20 Init-only Lean 4.36.0 theorems including utility_distance_duality, non_coalition_plus_coalition_cap, and proportional_coalition_quota (ALL_ZERO_BAD)
