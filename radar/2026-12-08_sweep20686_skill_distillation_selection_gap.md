# Sweep #20686 — Decompile to Learn: Self-Improving 3D Agents via Skill Distillation from Long-Horizon Trajectories (`arXiv:2612.11310`, Cycle #2234)

- **Date:** 2026-12-08
- **Paper:** *Decompile to Learn: Self-Improving 3D Agents via Skill Distillation from Long-Horizon Trajectories*, `arXiv:2612.11310` (`3D Agentic Skill Distillation & Trajectory Compression (cs.AI)`)
- **Contribution:** [#18900 — `contributions/2026-12-08_skill_distillation_selection_gap/NOTE.md`](../contributions/2026-12-08_skill_distillation_selection_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20716` | **Verifier SHA-256:** `79e36adb2fb879af2b1a21256f4f8d5fae76a5238cd751efcfbad7d826a414a4`
- **Verification:** **CLEAN PASS** — `python -W error verify_skill_distillation_selection_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SkillDistillationSelectionGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q distilled library evaluations confirming non-negative selection regret vs mean and step-count savings
- Formalized 20 Init-only Lean 4.36.0 theorems including meanRegretScaled_nonneg, selMax_comm, and horizonSaved_anti_k (ALL_ZERO_BAD)
