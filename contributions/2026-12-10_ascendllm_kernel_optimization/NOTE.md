# AscendLLM: Agentic Post-Training for Ascend Kernel Generation and Optimization (`arXiv:2612.09625`)

- **Cycle:** `#2880` | **Contrib:** `#23645` | **Sweep:** `#26226`
- **Opportunity ID:** `OPP-2026-12-10-26131`
- **Domain:** `Systems AI & Kernel Compilation, Ascend C Kernel Optimization (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_ascend_kernel_scoring.py`](./verify_ascend_kernel_scoring.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=49d80c60a4099b1f48f26fd4cf8434d5a811d4100de10a741d1073869489da70`
- **Lean 4.36.0 Module:** [`AscendLLMKernels.lean`](./AscendLLMKernels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized kernel latency score equivalence Score > 1/2 <-> T_cand < T_base, operator rubric normalization (20+30+50=100), supervision masking gates, and RSI stall triggers.

- Verified 3 exact-Q suites covering normalized speedup bounds, operator score ceilings (64 < 100), binary RSM/PEC supervision gates, and RSI capacity limits
- Formalized 20 Init-only Lean 4.36.0 theorems including sol_score_gt_half_iff, operator_score_max_bounded, and supervision_gate_pec_zero (ALL_ZERO_BAD)
