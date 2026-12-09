# TAIL: Efficient Task-Specific Fine-Tuning Data Selection via Token-Level Attention-Guided In-Context Learning (`arXiv:2612.11042`)

- **Cycle:** `#2309` | **Contrib:** `#19655` | **Sweep:** `#21651`
- **Opportunity ID:** `OPP-2026-12-09-21681`
- **Domain:** `Token-Level In-Context Utility & Data Selection (cs.CL, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_tail_token_utility_sum.py`](./verify_tail_token_utility_sum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=146ae705a0fb9bf957f3790c086ed009b51c5faea44271a00fa492c1b19742b8`
- **Lean 4.36.0 Module:** [`lean/TailTokenUtilitySum.lean`](./lean/TailTokenUtilitySum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies token-level log-likelihood utility telescoping sum_{t} (z_t^+ - z_t^-) = sum z_t^+ - sum z_t^- and nonnegative attention mass weighting.

- Verified 3 exact-Q token-level ICL utility and attention-weighted demonstration gains
- Formalized 20 Init-only Lean 4.36.0 theorems including seqUtil3_sum_split, seqUtil3_swap_pos, and attnWeighted_le_full (ALL_ZERO_BAD)
