# Sweep #23157 — B-TreeWM: A Watermark for LLM-Based Structured Decision Models (`arXiv:2612.10683`, Cycle #2481)

- **Date:** 2026-12-09
- **Paper:** *B-TreeWM: A Watermark for LLM-Based Structured Decision Models*, `arXiv:2612.10683` (`Tree Factor-Graph LLM Watermarking & Regret Bounds (cs.LG, cs.CR)`)
- **Contribution:** [#20986 — `contributions/2026-12-09_btree_watermark_regret/NOTE.md`](../contributions/2026-12-09_btree_watermark_regret/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22683` | **Verifier SHA-256:** `d03076ff6403e3c3c26360fed3acee28f7dae42d01537531c2d9b85e9b446535`
- **Verification:** **CLEAN PASS** — `python -W error verify_btree_watermark_regret.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BtreeWatermarkRegret.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q trust-region regret budget, tree min-marginal split M_k = U_k + D_k, and compatibility constraint checks
- Formalized 20 Init-only Lean 4.36.0 theorems including step_regret_monotone_choice, min_marginal_monotone, and margin_excess_pos (ALL_ZERO_BAD)
