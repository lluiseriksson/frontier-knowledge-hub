# LoopViM: Looped Visual Memory Transformer (`arXiv:2612.11715`)

- **Cycle:** `#2033` | **Contrib:** `#18544` | **Sweep:** `#20040`
- **Opportunity ID:** `OPP-2026-12-08-20070`
- **Domain:** `Looped Attention & Markov Contraction (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_loopvim_visual_memory_attention.py`](./verify_loopvim_visual_memory_attention.py) — `CHECKS=13`, `OVERALL: ALL PASS`, `CERT_SHA256=dff63650d8812fa7eef52536cf9da7170580727f475c0cc61ed2ce1a19c5b636`
- **Lean 4.36.0 Module:** [`lean/LoopvimVisualMemoryAttention.lean`](./lean/LoopvimVisualMemoryAttention.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies gather-broadcast attention matrix closure (beta_r * alpha_r row-stochastic), value convex-hull enclosure, and looped oscillation diameter contraction.

- Verified 13 exact-Q row-stochastic gather-broadcast compositions, convex hull bounds, and recurrent L_inf oscillation shrinkage
- Formalized 20 Init-only Lean 4.36.0 theorems including convexCombo_upper_bound, convexCombo_lower_bound, and stochastic_product_row_sum (ALL_ZERO_BAD)
