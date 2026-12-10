# Sweep #28284 — What Matters in sEMG-to-Pose Decoding? An empirical Study via a Human-governed Recursive Self-Improvement Harness (`arXiv:2612.08903`, Cycle #3158)

- **Date:** 2026-12-10
- **Paper:** *What Matters in sEMG-to-Pose Decoding? An empirical Study via a Human-governed Recursive Self-Improvement Harness*, `arXiv:2612.08903` (`Computer Vision / Machine Learning / Signal Processing (cs.CV; cs.LG; eess.SP)`)
- **Contribution:** [#25413 — `contributions/2026-12-10_semg_pose_ensemble/NOTE.md`](../contributions/2026-12-10_semg_pose_ensemble/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28189` | **Verifier SHA-256:** `c5f50f8d30fe62462d51e34dba7761a85d85ce6a33b9824828fec9c6975e3b41`
- **Verification:** **CLEAN PASS** — `python -W error verify_semg_pose_ensemble.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SemgPoseEnsemble.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ensemble-decoding suites confirming 128-denominator convex blend, exact offset+dynamic variance split, and positive L1 sign-cancellation gain
- Formalized 20 Init-only Lean 4.36.0 theorems including ensemble_simplex_sum_128, two_step_mse_offset_dyn_decomp, and kd_loss_convex_upper (ALL_ZERO_BAD)
