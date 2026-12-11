# Sweep #29890 — Extended Learning Self-Tuning Regulator: Learning What Repeats and Robust to Changes (`arXiv:2612.15412`, Cycle #3429)

- **Date:** 2026-12-11
- **Paper:** *Extended Learning Self-Tuning Regulator: Learning What Repeats and Robust to Changes*, `arXiv:2612.15412` (`Systems and Control (eess.SY); Robotics (cs.RO)`)
- **Contribution:** [#26799 — `contributions/2026-12-10_elstr_learning_self_tuning_regulator/NOTE.md`](../contributions/2026-12-10_elstr_learning_self_tuning_regulator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-29795` | **Verifier SHA-256:** `b7c4c592e6b45f71adcce589a7b585b1397cd2cae4d2923903b21572014dd3f9`
- **Verification:** **CLEAN PASS** — `python -W error verify_elstr_learning_self_tuning_regulator.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ElstrLearningSelfTuningRegulator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q adaptive-control suites confirming CI variance interpolation 5/11 in [1/4, 1], Kalman posterior contraction 1/7 in (0, 1), and 70-condition stats
- Formalized 20 Init-only Lean 4.36.0 theorems including cov_intersection_harmonic_lower, hybrid_blend_constant_invariant, and kalman_posterior_shrink_denom_pos (ALL_ZERO_BAD)
