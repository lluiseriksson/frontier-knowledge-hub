# Curating Synthetic Robot Data via Replay Consistency in Learned Dynamics (`arXiv:2612.08489`)

- **Cycle:** `#3292` | **Contrib:** `#25877` | **Sweep:** `#28863`
- **Opportunity ID:** `OPP-2026-12-10-28768`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_replay_consistency_robot.py`](./verify_replay_consistency_robot.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aced39516cbd0d312d32797e3aafe3988a9e1a9b2b04cd9b0268dd1ae8e45d58`
- **Lean 4.36.0 Module:** [`ReplayConsistencyRobot.lean`](./ReplayConsistencyRobot.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 8-DOF normalized squared replay discrepancy d_real = 9/32 >= 0 (eq:d_real), cycle-consistency rollout score e(tau) = 1/4 with top-M rank filtering (eq:cycle), and SO(3) trace chordal cosine bound (tr(Q) - 1)/2 in [-1, 1] (eq:theta).

- Verified 3 exact-Q synthetic robotics replay suites confirming 8-DOF pose discrepancy 9/32, horizon cycle consistency 1/4, and SO(3) rotation cosine extremes
- Formalized 20 Init-only Lean 4.36.0 theorems including trace_so3_interval, flow_matching_residual_sq, and metric_step_sq_nonneg (ALL_ZERO_BAD)
