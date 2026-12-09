# Sweep #22648 — Residual-based Composite Adaptive Backstepping Control for Articulated Soft Robots with Uncertain Elastic Model (`arXiv:2612.10801`, Cycle #2416)

- **Date:** 2026-12-09
- **Paper:** *Residual-based Composite Adaptive Backstepping Control for Articulated Soft Robots with Uncertain Elastic Model*, `arXiv:2612.10801` (`Articulated Soft-Robot Adaptive Backstepping Control (cs.RO)`)
- **Contribution:** [#20542 — `contributions/2026-12-09_soft_robot_backstepping_sum_diff/NOTE.md`](../contributions/2026-12-09_soft_robot_backstepping_sum_diff/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22238` | **Verifier SHA-256:** `1a0f9addd2db83de84b586b463e042803850fe63b82e57b8a1d11c0ceec6e93b`
- **Verification:** **CLEAN PASS** — `python -W error verify_soft_robot_backstepping_sum_diff.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SoftRobotBacksteppingSumDiff.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sum/difference motor bijection, strict negative backstepping gain -(sigma1+sigma2) < 0, and odd elastic spring checks
- Formalized 20 Init-only Lean 4.36.0 theorems including thSum2_diff2_sq_id, hCoupled_reorg, and lGain_neg (ALL_ZERO_BAD)
