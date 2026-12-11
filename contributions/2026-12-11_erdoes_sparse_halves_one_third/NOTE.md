# Sparse halves above one third (`arXiv:2612.17292`)

- **Cycle:** `#3492` | **Contrib:** `#27247` | **Sweep:** `#30398`
- **Opportunity ID:** `OPP-2026-12-11-30303`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_erdoes_sparse_halves_one_third.py`](./verify_erdoes_sparse_halves_one_third.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=32ffa16a5be30886c6bdfb5cedb6bae5fe162a42b24898f32406a34ac2dfa96e`
- **Lean 4.36.0 Module:** [`ErdoesSparseHalvesOneThird.lean`](./ErdoesSparseHalvesOneThird.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Erdos sparse-halves proof e(H_half) <= n^2/50 for triangle-free n-vertex graphs with delta(H) > n/3 via balanced C_5 blowup extremal geometry, Vega-graph n/15 & n/10 & 5n/48 matching/border reductions, and parallelogram completion cost identity (eq:completion-cost).

- Verified 3 exact-Q extremal combinatorics suites confirming C_5 blowup bounds, Vega-graph threshold hierarchy, and parallelogram completion cost equality
- Formalized 20 Init-only Lean 4.36.0 theorems including completion_cost_parallelogram, c5_blowup_min_degree_gt_third, and pair_orders_sum_c (ALL_ZERO_BAD)
