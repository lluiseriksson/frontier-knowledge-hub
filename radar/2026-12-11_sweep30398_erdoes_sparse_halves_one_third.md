# Sweep #30398 — Sparse halves above one third (`arXiv:2612.17292`, Cycle #3492)

- **Date:** 2026-12-11
- **Paper:** *Sparse halves above one third*, `arXiv:2612.17292` (`Combinatorics (math.CO)`)
- **Contribution:** [#27247 — `contributions/2026-12-11_erdoes_sparse_halves_one_third/NOTE.md`](../contributions/2026-12-11_erdoes_sparse_halves_one_third/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30303` | **Verifier SHA-256:** `32ffa16a5be30886c6bdfb5cedb6bae5fe162a42b24898f32406a34ac2dfa96e`
- **Verification:** **CLEAN PASS** — `python -W error verify_erdoes_sparse_halves_one_third.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ErdoesSparseHalvesOneThird.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q extremal combinatorics suites confirming C_5 blowup bounds, Vega-graph threshold hierarchy, and parallelogram completion cost equality
- Formalized 20 Init-only Lean 4.36.0 theorems including completion_cost_parallelogram, c5_blowup_min_degree_gt_third, and pair_orders_sum_c (ALL_ZERO_BAD)
