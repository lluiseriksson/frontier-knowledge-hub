# B-TreeWM: A Watermark for LLM-Based Structured Decision Models (`arXiv:2612.10683`)

- **Cycle:** `#2481` | **Contrib:** `#20986` | **Sweep:** `#23157`
- **Opportunity ID:** `OPP-2026-12-09-22683`
- **Domain:** `Tree Factor-Graph LLM Watermarking & Regret Bounds (cs.LG, cs.CR)`
- **Python Verifier (`-W error`):** [`verify_btree_watermark_regret.py`](./verify_btree_watermark_regret.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d03076ff6403e3c3c26360fed3acee28f7dae42d01537531c2d9b85e9b446535`
- **Lean 4.36.0 Module:** [`lean/BtreeWatermarkRegret.lean`](./lean/BtreeWatermarkRegret.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies structured trust-region regret polytope R(y) <= R(y_opt) + eps, upward-downward min-marginal decomposition M_k = U_k + D_k, and margin excess.

- Verified 3 exact-Q trust-region regret budget, tree min-marginal split M_k = U_k + D_k, and compatibility constraint checks
- Formalized 20 Init-only Lean 4.36.0 theorems including step_regret_monotone_choice, min_marginal_monotone, and margin_excess_pos (ALL_ZERO_BAD)
