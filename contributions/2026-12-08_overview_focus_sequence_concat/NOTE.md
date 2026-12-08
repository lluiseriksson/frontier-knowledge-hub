# LOL: A Lightweight Vision Backbone with Overview-Guided Context Integration (`arXiv:2612.11260`)

- **Cycle:** `#2213` | **Contrib:** `#18879` | **Sweep:** `#20665`
- **Opportunity ID:** `OPP-2026-12-08-20695`
- **Domain:** `Vision Backbones & Overview-Focus Joint Attention (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_overview_focus_sequence_concat.py`](./verify_overview_focus_sequence_concat.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8478d45b2b2e70c5b4d9fd9831001c7380553c37bd70963ef7771ae44e9ad848`
- **Lean 4.36.0 Module:** [`lean/OverviewFocusSequenceConcat.lean`](./lean/OverviewFocusSequenceConcat.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies overview-focus concatenated sequence attention partition (N_o + N_f)^2 = N_o^2 + 2 N_o N_f + N_f^2 and auxiliary loss dominance.

- Verified 3 exact-Q feature resolution schedules confirming blockwise joint attention counts and auxiliary CE loss dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including jointAttnPairs_eq_decomp, jointAttnPairs_ge_sum_sq, and totalLoss_ge_task (ALL_ZERO_BAD)
