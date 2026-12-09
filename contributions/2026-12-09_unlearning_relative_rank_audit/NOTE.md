# Does LLM Unlearning Really Forget? Auditing Membership via Relative Rank Comparison (`arXiv:2612.10811`)

- **Cycle:** `#2410` | **Contrib:** `#20536` | **Sweep:** `#22642`
- **Opportunity ID:** `OPP-2026-12-09-22232`
- **Domain:** `LLM Unlearning Membership Auditing & Relative Rank Comparison (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_unlearning_relative_rank_audit.py`](./verify_unlearning_relative_rank_audit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ccb3ac4f2cf216f5d4afa5461d0ded0e6cfe2caae95335ca08d1c6e6fa1053f7`
- **Lean 4.36.0 Module:** [`lean/UnlearningRelativeRankAudit.lean`](./lean/UnlearningRelativeRankAudit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clipped pairwise relative-rank audit score [pi_U - pi_R]_+ in [0, 1], zero score under true unlearning, and window bounds.

- Verified 3 exact-Q pairwise preference gap, unlearning zero-audit invariance, and reference boundary window checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hingePlus_idempotent, rankAudit_zero_unlearned, and meanSum2_le_twice_max (ALL_ZERO_BAD)
