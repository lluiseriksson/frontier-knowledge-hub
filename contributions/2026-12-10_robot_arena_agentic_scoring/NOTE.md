# RobotArena 360: Open-World Robot Evaluation with Simulation-Native Agentic Scoring (`arXiv:2612.15479`)

- **Cycle:** `#3368` | **Contrib:** `#26303` | **Sweep:** `#29384`
- **Opportunity ID:** `OPP-2026-12-10-29289`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_robot_arena_agentic_scoring.py`](./verify_robot_arena_agentic_scoring.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=058ecdb02a34811c16556f092474f54685c85598f08124b31a9716f2c618ec36`
- **Lean 4.36.0 Module:** [`RobotArenaAgenticScoring.lean`](./RobotArenaAgenticScoring.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clipped milestone contraction rho_k(t) & precondition dependency gating (eq:contract, eq:gate-soft), weighted convex evaluator progress 5/6 in [0, 1] (eq:score, eq:phi), and physical acceptance envelopes across 20x6 DROID benchmarks (eq:app_accept).

- Verified 3 exact-Q robotic simulation scoring suites confirming clipped contraction progress, dependency gate monotonicity, and convex milestone sums
- Formalized 20 Init-only Lean 4.36.0 theorems including convex_milestone_upper, precondition_gate_monotone, and droid_eval_matrix_count (ALL_ZERO_BAD)
