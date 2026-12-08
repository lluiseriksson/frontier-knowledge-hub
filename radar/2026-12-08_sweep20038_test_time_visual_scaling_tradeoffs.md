# Sweep #20038 — How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies (`arXiv:2612.11710`, Cycle #2031)

- **Date:** 2026-12-08
- **Paper:** *How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies*, `arXiv:2612.11710` (`Inference-Time Scaling & Order Statistics (cs.CV)`)
- **Contribution:** [#18542 — `contributions/2026-12-08_test_time_visual_scaling_tradeoffs/NOTE.md`](../contributions/2026-12-08_test_time_visual_scaling_tradeoffs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20068` | **Verifier SHA-256:** `853e6fb5eaaf278f86fe31900cee53b09d5a6566754cb28b93fb534d8362ec22`
- **Verification:** **CLEAN PASS** — `python -W error verify_test_time_visual_scaling_tradeoffs.py` -> `CHECKS=22`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TestTimeVisualScalingTradeoffs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 22 exact-Q Best-of-N expected maximum trajectories and hybrid breadth-depth compute/latency feasibility frontiers
- Formalized 20 Init-only Lean 4.36.0 theorems including hybrid_seq_le_compute, hybrid_compute_monotone_m, and best_of_n_monotone_step (ALL_ZERO_BAD)
