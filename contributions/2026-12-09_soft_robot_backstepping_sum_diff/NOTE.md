# Residual-based Composite Adaptive Backstepping Control for Articulated Soft Robots with Uncertain Elastic Model (`arXiv:2612.10801`)

- **Cycle:** `#2416` | **Contrib:** `#20542` | **Sweep:** `#22648`
- **Opportunity ID:** `OPP-2026-12-09-22238`
- **Domain:** `Articulated Soft-Robot Adaptive Backstepping Control (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_soft_robot_backstepping_sum_diff.py`](./verify_soft_robot_backstepping_sum_diff.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1a0f9addd2db83de84b586b463e042803850fe63b82e57b8a1d11c0ceec6e93b`
- **Lean 4.36.0 Module:** [`lean/SoftRobotBacksteppingSumDiff.lean`](./lean/SoftRobotBacksteppingSumDiff.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sum/difference motor coordinate bijection polarization (t1+t2)^2 + (t1-t2)^2 = 2*(t1^2+t2^2) and negative input gain l < 0.

- Verified 3 exact-Q sum/difference motor bijection, strict negative backstepping gain -(sigma1+sigma2) < 0, and odd elastic spring checks
- Formalized 20 Init-only Lean 4.36.0 theorems including thSum2_diff2_sq_id, hCoupled_reorg, and lGain_neg (ALL_ZERO_BAD)
