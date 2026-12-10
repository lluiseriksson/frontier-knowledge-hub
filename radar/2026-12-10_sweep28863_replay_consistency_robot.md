# Sweep #28863 — Curating Synthetic Robot Data via Replay Consistency in Learned Dynamics (`arXiv:2612.08489`, Cycle #3292)

- **Date:** 2026-12-10
- **Paper:** *Curating Synthetic Robot Data via Replay Consistency in Learned Dynamics*, `arXiv:2612.08489` (`Robotics (cs.RO)`)
- **Contribution:** [#25877 — `contributions/2026-12-10_replay_consistency_robot/NOTE.md`](../contributions/2026-12-10_replay_consistency_robot/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28768` | **Verifier SHA-256:** `aced39516cbd0d312d32797e3aafe3988a9e1a9b2b04cd9b0268dd1ae8e45d58`
- **Verification:** **CLEAN PASS** — `python -W error verify_replay_consistency_robot.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReplayConsistencyRobot.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q synthetic robotics replay suites confirming 8-DOF pose discrepancy 9/32, horizon cycle consistency 1/4, and SO(3) rotation cosine extremes
- Formalized 20 Init-only Lean 4.36.0 theorems including trace_so3_interval, flow_matching_residual_sq, and metric_step_sq_nonneg (ALL_ZERO_BAD)
