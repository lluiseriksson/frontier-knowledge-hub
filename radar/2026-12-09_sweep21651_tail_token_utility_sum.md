# Sweep #21651 — TAIL: Efficient Task-Specific Fine-Tuning Data Selection via Token-Level Attention-Guided In-Context Learning (`arXiv:2612.11042`, Cycle #2309)

- **Date:** 2026-12-09
- **Paper:** *TAIL: Efficient Task-Specific Fine-Tuning Data Selection via Token-Level Attention-Guided In-Context Learning*, `arXiv:2612.11042` (`Token-Level In-Context Utility & Data Selection (cs.CL, cs.AI)`)
- **Contribution:** [#19655 — `contributions/2026-12-09_tail_token_utility_sum/NOTE.md`](../contributions/2026-12-09_tail_token_utility_sum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21681` | **Verifier SHA-256:** `146ae705a0fb9bf957f3790c086ed009b51c5faea44271a00fa492c1b19742b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_tail_token_utility_sum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TailTokenUtilitySum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q token-level ICL utility and attention-weighted demonstration gains
- Formalized 20 Init-only Lean 4.36.0 theorems including seqUtil3_sum_split, seqUtil3_swap_pos, and attnWeighted_le_full (ALL_ZERO_BAD)
