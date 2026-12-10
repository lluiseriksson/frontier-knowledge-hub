# Sweep #29839 — MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design (`arXiv:2612.15467`, Cycle #3378)

- **Date:** 2026-12-10
- **Paper:** *MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design*, `arXiv:2612.15467` (`Machine Learning (cs.LG); Distributed, Parallel, and Cluster Computing (cs.DC)`)
- **Contribution:** [#26748 — `contributions/2026-12-10_mixloop_mixed_depth_serving/NOTE.md`](../contributions/2026-12-10_mixloop_mixed_depth_serving/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29744` | **Verifier SHA-256:** `7701e52e586054588b85fd9a703458deb25cdb0ba9494b6bbbc4d65e375f4728`
- **Verification:** **CLEAN PASS** — `python -W error verify_mixloop_mixed_depth_serving.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MixLoopMixedDepthServing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q looped-LM adaptation suites confirming SVD tail truncation residuals, fixed-depth risk bounds, and shared-backbone memory savings
- Formalized 20 Init-only Lean 4.36.0 theorems including svd_residual_tail_monotone, excess_risk_strict_improvement, and shared_backbone_memory_saving (ALL_ZERO_BAD)
