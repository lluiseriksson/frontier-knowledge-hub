# Extended Learning Self-Tuning Regulator: Learning What Repeats and Robust to Changes (`arXiv:2612.15412`)

- **Cycle:** `#3429` | **Contrib:** `#26799` | **Sweep:** `#29890`
- **Opportunity ID:** `OPP-2026-12-11-29795`
- **Domain:** `Systems and Control (eess.SY); Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_elstr_learning_self_tuning_regulator.py`](./verify_elstr_learning_self_tuning_regulator.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b7c4c592e6b45f71adcce589a7b585b1397cd2cae4d2923903b21572014dd3f9`
- **Lean 4.36.0 Module:** [`ElstrLearningSelfTuningRegulator.lean`](./ElstrLearningSelfTuningRegulator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Covariance Intersection harmonic precision bounds & hybrid STR/ELSTR convex parameter blend (eq:ci, eq:hybrid), scalar Kalman RLS posterior shrinkage 1 - kappa*psi in (0, 1) with Mahalanobis d_X >= 0 (eq:conf), and 70-condition benchmark margins (48/54 ELSTR vs ILC, 41/70 ELSTR+ref).

- Verified 3 exact-Q adaptive-control suites confirming CI variance interpolation 5/11 in [1/4, 1], Kalman posterior contraction 1/7 in (0, 1), and 70-condition stats
- Formalized 20 Init-only Lean 4.36.0 theorems including cov_intersection_harmonic_lower, hybrid_blend_constant_invariant, and kalman_posterior_shrink_denom_pos (ALL_ZERO_BAD)
