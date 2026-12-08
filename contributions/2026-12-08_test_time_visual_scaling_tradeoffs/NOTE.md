# How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies (`arXiv:2612.11710`)

- **Cycle:** `#2031` | **Contrib:** `#18542` | **Sweep:** `#20038`
- **Opportunity ID:** `OPP-2026-12-08-20068`
- **Domain:** `Inference-Time Scaling & Order Statistics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_test_time_visual_scaling_tradeoffs.py`](./verify_test_time_visual_scaling_tradeoffs.py) — `CHECKS=22`, `OVERALL: ALL PASS`, `CERT_SHA256=853e6fb5eaaf278f86fe31900cee53b09d5a6566754cb28b93fb534d8362ec22`
- **Lean 4.36.0 Module:** [`lean/TestTimeVisualScalingTradeoffs.lean`](./lean/TestTimeVisualScalingTradeoffs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Best-of-N expected-maximum order-statistic monotonicity via exact CDF telescoping and depth-breadth compute frontier B_comp = M*D >= D_seq.

- Verified 22 exact-Q Best-of-N expected maximum trajectories and hybrid breadth-depth compute/latency feasibility frontiers
- Formalized 20 Init-only Lean 4.36.0 theorems including hybrid_seq_le_compute, hybrid_compute_monotone_m, and best_of_n_monotone_step (ALL_ZERO_BAD)
