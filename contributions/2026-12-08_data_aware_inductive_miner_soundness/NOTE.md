# Data-Aware Inductive Miner (Extended Version) (`arXiv:2612.11704`)

- **Cycle:** `#2023` | **Contrib:** `#18534` | **Sweep:** `#20030`
- **Opportunity ID:** `OPP-2026-12-08-20060`
- **Domain:** `Process Discovery & Symbolic Guard Synthesis (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_data_aware_inductive_miner_soundness.py`](./verify_data_aware_inductive_miner_soundness.py) — `CHECKS=69`, `OVERALL: ALL PASS`, `CERT_SHA256=042ff2e3fbe8c6d1cada64096bfafee765089ad257afee7d39dbcb784a037a2c`
- **Lean 4.36.0 Module:** [`lean/DataAwareInductiveMinerSoundness.lean`](./lean/DataAwareInductiveMinerSoundness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies disjoint non-empty cut alphabet partitions, exclusive-choice directly-follows isolation, and 1-hot completeness/mutual exclusivity of DAPT branch and loop guards.

- Verified 69 exact cut-partition isolation checks and 1-hot branch/redo-loop guard evaluations across symbolic thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including three_branch_guard_sum, mutual_excl_not_both, and threshold_split_decidable (ALL_ZERO_BAD)
