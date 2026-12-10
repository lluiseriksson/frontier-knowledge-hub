# Tracking in a Pneumatic Soft Robot with Learned Koopman Controllers: An Experimental Comparison (`arXiv:2612.09952`)

- **Cycle:** `#2759` | **Contrib:** `#22779` | **Sweep:** `#25215`
- **Opportunity ID:** `OPP-2026-12-09-25120`
- **Domain:** `Control Theory & Robotics, Learned Koopman Soft-Robot Control (cs.RO, eess.SY)`
- **Python Verifier (`-W error`):** [`verify_koopman_soft_robot.py`](./verify_koopman_soft_robot.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c043475d0df618a2c52fe97c9b152c06c970a351391fb52b6a5c38d55bac3baa`
- **Lean 4.36.0 Module:** [`lean/KoopmanSoftRobotControl.lean`](./lean/KoopmanSoftRobotControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies lifted Koopman Duhamel rollout ([37/48, 23/18]), discrete Lyapunov Stein PD certificate det(Q)=23, and affine z-score moment invariance (mu=2).

- Verified 3 exact-Q suites over 3-step lifted Koopman Duhamel rollouts, Schur discrete Lyapunov decay (detQ=23), and affine z-score invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including koopStep_two_step_duhamel, zScoreDiff_centered_sum, and lyapQuad_monotone_p (ALL_ZERO_BAD)
