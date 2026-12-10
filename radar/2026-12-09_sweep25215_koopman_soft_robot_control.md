# Sweep #25215 — Tracking in a Pneumatic Soft Robot with Learned Koopman Controllers: An Experimental Comparison (`arXiv:2612.09952`, Cycle #2759)

- **Date:** 2026-12-09
- **Paper:** *Tracking in a Pneumatic Soft Robot with Learned Koopman Controllers: An Experimental Comparison*, `arXiv:2612.09952` (`Control Theory & Robotics, Learned Koopman Soft-Robot Control (cs.RO, eess.SY)`)
- **Contribution:** [#22779 — `contributions/2026-12-09_koopman_soft_robot_control/NOTE.md`](../contributions/2026-12-09_koopman_soft_robot_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25120` | **Verifier SHA-256:** `c043475d0df618a2c52fe97c9b152c06c970a351391fb52b6a5c38d55bac3baa`
- **Verification:** **CLEAN PASS** — `python -W error verify_koopman_soft_robot.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KoopmanSoftRobotControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 3-step lifted Koopman Duhamel rollouts, Schur discrete Lyapunov decay (detQ=23), and affine z-score invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including koopStep_two_step_duhamel, zScoreDiff_centered_sum, and lyapQuad_monotone_p (ALL_ZERO_BAD)
