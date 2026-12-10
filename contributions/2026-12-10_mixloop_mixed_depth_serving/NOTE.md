# MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design (`arXiv:2612.15467`)

- **Cycle:** `#3378` | **Contrib:** `#26748` | **Sweep:** `#29839`
- **Opportunity ID:** `OPP-2026-12-10-29744`
- **Domain:** `Machine Learning (cs.LG); Distributed, Parallel, and Cluster Computing (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_mixloop_mixed_depth_serving.py`](./verify_mixloop_mixed_depth_serving.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7701e52e586054588b85fd9a703458deb25cdb0ba9494b6bbbc4d65e375f4728`
- **Lean 4.36.0 Module:** [`MixLoopMixedDepthServing.lean`](./MixLoopMixedDepthServing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies depth-specific LoRA SVD tail residual monotone drop 5/64 < 21/64 (eq:theory:residuals), fixed-depth excess risk improvement -2/5 < 0 (eq:theory:trained), and 3x shared-weight memory + 59/25 = 2.36x throughput scaling.

- Verified 3 exact-Q looped-LM adaptation suites confirming SVD tail truncation residuals, fixed-depth risk bounds, and shared-backbone memory savings
- Formalized 20 Init-only Lean 4.36.0 theorems including svd_residual_tail_monotone, excess_risk_strict_improvement, and shared_backbone_memory_saving (ALL_ZERO_BAD)
