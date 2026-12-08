# Sweep #20030 — Data-Aware Inductive Miner (Extended Version) (`arXiv:2612.11704`, Cycle #2023)

- **Date:** 2026-12-08
- **Paper:** *Data-Aware Inductive Miner (Extended Version)*, `arXiv:2612.11704` (`Process Discovery & Symbolic Guard Synthesis (cs.AI)`)
- **Contribution:** [#18534 — `contributions/2026-12-08_data_aware_inductive_miner_soundness/NOTE.md`](../contributions/2026-12-08_data_aware_inductive_miner_soundness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20060` | **Verifier SHA-256:** `042ff2e3fbe8c6d1cada64096bfafee765089ad257afee7d39dbcb784a037a2c`
- **Verification:** **CLEAN PASS** — `python -W error verify_data_aware_inductive_miner_soundness.py` -> `CHECKS=69`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DataAwareInductiveMinerSoundness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 69 exact cut-partition isolation checks and 1-hot branch/redo-loop guard evaluations across symbolic thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including three_branch_guard_sum, mutual_excl_not_both, and threshold_split_decidable (ALL_ZERO_BAD)
