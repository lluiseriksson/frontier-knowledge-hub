# MIRROR: Motion-Internalized Reasoning with Reciprocal On-Policy Reinforcement for Unified Motion Generation and Understanding (`arXiv:2612.11000`)

- **Cycle:** `#2326` | **Contrib:** `#19672` | **Sweep:** `#21668`
- **Opportunity ID:** `OPP-2026-12-09-21698`
- **Domain:** `Reciprocal Motion-Language On-Policy RL (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_mirror_reciprocal_reward_bounds.py`](./verify_mirror_reciprocal_reward_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a454ea5fb68eaf3f760e945a2fc7188153c07fd15258b67839fc22ec9f7c5ad3`
- **Lean 4.36.0 Module:** [`lean/MirrorReciprocalRewardBounds.lean`](./lean/MirrorReciprocalRewardBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MIRROR reciprocal GRPO clipped advantage lower bound and penalty-only jerk/foot-skating bound totalReward <= taskReward for r_phy <= 0.

- Verified 3 exact-Q MIRROR T2M/M2T reciprocal GRPO rollouts confirming clipped surrogate bounds and physical penalty monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including fullReward_le_task, grpoSurr_le_clipped, and clampI_eq_self (ALL_ZERO_BAD)
