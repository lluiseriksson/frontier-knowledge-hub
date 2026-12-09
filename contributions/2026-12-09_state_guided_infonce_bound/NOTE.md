# State-Assisted Guidance for Efficient Visual Reinforcement Learning (`arXiv:2612.11022`)

- **Cycle:** `#2319` | **Contrib:** `#19665` | **Sweep:** `#21661`
- **Opportunity ID:** `OPP-2026-12-09-21691`
- **Domain:** `State-Guided Visual Reinforcement Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_state_guided_infonce_bound.py`](./verify_state_guided_infonce_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3d5b6eff8c358e3b3adbb0d5e5a22b67b9b289e8ad68d954f45b18f875ecc9ce`
- **Lean 4.36.0 Module:** [`lean/StateGuidedInfonceBound.lean`](./lean/StateGuidedInfonceBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies InfoNCE probability partition conservation I_NCE + L_NCE = log N, uniform-score dominance gap, and dual-branch representation loss monotonicity.

- Verified 3 exact-Q InfoNCE contrastive partitions confirming p_ii + p_tail = 1 and L_repr >= L_NCE
- Formalized 20 Init-only Lean 4.36.0 theorems including uniform_beats_gap, miEstimate_conservation, and reprLoss_ge_nce (ALL_ZERO_BAD)
