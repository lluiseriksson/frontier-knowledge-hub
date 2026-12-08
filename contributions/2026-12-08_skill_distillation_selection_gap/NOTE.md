# Decompile to Learn: Self-Improving 3D Agents via Skill Distillation from Long-Horizon Trajectories (`arXiv:2612.11310`)

- **Cycle:** `#2234` | **Contrib:** `#18900` | **Sweep:** `#20686`
- **Opportunity ID:** `OPP-2026-12-08-20716`
- **Domain:** `3D Agentic Skill Distillation & Trajectory Compression (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_skill_distillation_selection_gap.py`](./verify_skill_distillation_selection_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=79e36adb2fb879af2b1a21256f4f8d5fae76a5238cd751efcfbad7d826a414a4`
- **Lean 4.36.0 Module:** [`lean/SkillDistillationSelectionGap.lean`](./lean/SkillDistillationSelectionGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies optimal skill selection dominance max S* >= mean S_k and distilled trajectory horizon savings raw - k * L >= 0.

- Verified 3 exact-Q distilled library evaluations confirming non-negative selection regret vs mean and step-count savings
- Formalized 20 Init-only Lean 4.36.0 theorems including meanRegretScaled_nonneg, selMax_comm, and horizonSaved_anti_k (ALL_ZERO_BAD)
