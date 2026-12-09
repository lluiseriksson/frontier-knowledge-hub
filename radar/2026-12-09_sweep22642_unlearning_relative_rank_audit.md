# Sweep #22642 — Does LLM Unlearning Really Forget? Auditing Membership via Relative Rank Comparison (`arXiv:2612.10811`, Cycle #2410)

- **Date:** 2026-12-09
- **Paper:** *Does LLM Unlearning Really Forget? Auditing Membership via Relative Rank Comparison*, `arXiv:2612.10811` (`LLM Unlearning Membership Auditing & Relative Rank Comparison (cs.CR)`)
- **Contribution:** [#20536 — `contributions/2026-12-09_unlearning_relative_rank_audit/NOTE.md`](../contributions/2026-12-09_unlearning_relative_rank_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22232` | **Verifier SHA-256:** `ccb3ac4f2cf216f5d4afa5461d0ded0e6cfe2caae95335ca08d1c6e6fa1053f7`
- **Verification:** **CLEAN PASS** — `python -W error verify_unlearning_relative_rank_audit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UnlearningRelativeRankAudit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q pairwise preference gap, unlearning zero-audit invariance, and reference boundary window checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hingePlus_idempotent, rankAudit_zero_unlearned, and meanSum2_le_twice_max (ALL_ZERO_BAD)
