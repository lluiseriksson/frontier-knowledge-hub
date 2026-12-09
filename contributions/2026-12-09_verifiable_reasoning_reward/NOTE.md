# Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure (`arXiv:2612.10679`)

- **Cycle:** `#2484` | **Contrib:** `#20989` | **Sweep:** `#23160`
- **Opportunity ID:** `OPP-2026-12-09-22686`
- **Domain:** `Process-Supervised Verifiable Logical Reasoning & Reward Ordering (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_verifiable_reasoning_reward.py`](./verify_verifiable_reasoning_reward.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=35be2f2a7fa5b8ff1819f20ba323e66b0eadcd5f3bac09ac89f760e185b0f3a6`
- **Lean 4.36.0 Module:** [`lean/VerifiableReasoningReward.lean`](./lean/VerifiableReasoningReward.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies process edge-verification score |E_ok|/|E| in [0,1], hierarchical reward separation -1 < 0 < 1 + alpha R_proc, and trace conservation.

- Verified 3 exact-Q R_VERS verification ratio, hierarchical reward ladder ordering, and reasoning edge conservation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reward_correct_ge_one, reward_beats_format_fail, and reward_gap_between_correct (ALL_ZERO_BAD)
