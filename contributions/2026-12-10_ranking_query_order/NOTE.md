# When Query Order Changes the Cost of Ranking from Rounded Summaries (`arXiv:2612.09019`)

- **Cycle:** `#3112` | **Contrib:** `#25002` | **Sweep:** `#27793`
- **Opportunity ID:** `OPP-2026-12-10-27698`
- **Domain:** `Statistics Theory / Machine Learning (stat.ML; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_ranking_query_order.py`](./verify_ranking_query_order.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b2683a63e1a8dd757774aa812aca1c07695161bccb88a56bcad5de3d3f9eec1e`
- **Lean 4.36.0 Module:** [`RankingQueryOrder.lean`](./RankingQueryOrder.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact split utility gain U(S0)+U(S1)-U(S) = sum min(|d0|,|d1|) eq:utility/eq:gain, scalar triangle surplus, and Lagrangian query-cost amplification eq:paid.

- Verified 3 exact-Q query-complexity suites confirming exact split-gain nonnegativity on pairwise score differences and monotone amplification C_pre* > (tau - A0)/lambda
- Formalized 20 Init-only Lean 4.36.0 theorems including utility_split_gain_opp_sign_le, amplification_factor_gt_one, and paid_cost_exceeds_unamplified (ALL_ZERO_BAD)
