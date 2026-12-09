# Sweep #21661 — State-Assisted Guidance for Efficient Visual Reinforcement Learning (`arXiv:2612.11022`, Cycle #2319)

- **Date:** 2026-12-09
- **Paper:** *State-Assisted Guidance for Efficient Visual Reinforcement Learning*, `arXiv:2612.11022` (`State-Guided Visual Reinforcement Learning (cs.LG)`)
- **Contribution:** [#19665 — `contributions/2026-12-09_state_guided_infonce_bound/NOTE.md`](../contributions/2026-12-09_state_guided_infonce_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21691` | **Verifier SHA-256:** `3d5b6eff8c358e3b3adbb0d5e5a22b67b9b289e8ad68d954f45b18f875ecc9ce`
- **Verification:** **CLEAN PASS** — `python -W error verify_state_guided_infonce_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StateGuidedInfonceBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q InfoNCE contrastive partitions confirming p_ii + p_tail = 1 and L_repr >= L_NCE
- Formalized 20 Init-only Lean 4.36.0 theorems including uniform_beats_gap, miEstimate_conservation, and reprLoss_ge_nce (ALL_ZERO_BAD)
