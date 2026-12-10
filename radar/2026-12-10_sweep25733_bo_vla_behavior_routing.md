# Sweep #25733 — BO-VLA: Behavior Routing and Object Grounding for Compositional Generalization in Vision-Language-Action Models (`arXiv:2612.09814`, Cycle #2832)

- **Date:** 2026-12-10
- **Paper:** *BO-VLA: Behavior Routing and Object Grounding for Compositional Generalization in Vision-Language-Action Models*, `arXiv:2612.09814` (`Robotics & Compositional VLA Routing, BO-VLA (cs.RO)`)
- **Contribution:** [#23222 — `contributions/2026-12-10_bo_vla_behavior_routing/NOTE.md`](../contributions/2026-12-10_bo_vla_behavior_routing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25638` | **Verifier SHA-256:** `832a8ae05c46f2bafcebe74d5f4b81a2458c6ed5b59567be11e302a62c21527e`
- **Verification:** **CLEAN PASS** — `python -W error verify_bovla_routing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BOVLARouting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering LoRA behavior-expert counts, exact Lagrange load-balancing inequality, and auxiliary gradient clipping
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_experts, load_balance_two_ge_square, and gradient_clip_bounded_by_pat (ALL_ZERO_BAD)
