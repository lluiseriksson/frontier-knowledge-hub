# Sweep #27793 — When Query Order Changes the Cost of Ranking from Rounded Summaries (`arXiv:2612.09019`, Cycle #3112)

- **Date:** 2026-12-10
- **Paper:** *When Query Order Changes the Cost of Ranking from Rounded Summaries*, `arXiv:2612.09019` (`Statistics Theory / Machine Learning (stat.ML; cs.LG)`)
- **Contribution:** [#25002 — `contributions/2026-12-10_ranking_query_order/NOTE.md`](../contributions/2026-12-10_ranking_query_order/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27698` | **Verifier SHA-256:** `b2683a63e1a8dd757774aa812aca1c07695161bccb88a56bcad5de3d3f9eec1e`
- **Verification:** **CLEAN PASS** — `python -W error verify_ranking_query_order.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RankingQueryOrder.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q query-complexity suites confirming exact split-gain nonnegativity on pairwise score differences and monotone amplification C_pre* > (tau - A0)/lambda
- Formalized 20 Init-only Lean 4.36.0 theorems including utility_split_gain_opp_sign_le, amplification_factor_gt_one, and paid_cost_exceeds_unamplified (ALL_ZERO_BAD)
