# What Matters in sEMG-to-Pose Decoding? An empirical Study via a Human-governed Recursive Self-Improvement Harness (`arXiv:2612.08903`)

- **Cycle:** `#3158` | **Contrib:** `#25413` | **Sweep:** `#28284`
- **Opportunity ID:** `OPP-2026-12-10-28189`
- **Domain:** `Computer Vision / Machine Learning / Signal Processing (cs.CV; cs.LG; eess.SP)`
- **Python Verifier (`-W error`):** [`verify_semg_pose_ensemble.py`](./verify_semg_pose_ensemble.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c5f50f8d30fe62462d51e34dba7761a85d85ce6a33b9824828fec9c6975e3b41`
- **Lean 4.36.0 Module:** [`SemgPoseEnsemble.lean`](./SemgPoseEnsemble.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact ensemble simplex weights 45/64+15/128+15/128+1/16=1 eq:ens12, window-offset plus dynamic MSE decomposition eq:mse_decomp, and pointwise L1 cancellation gain c >= 0 eq:l1_pointwise/eq:l1_cancel.

- Verified 3 exact-Q ensemble-decoding suites confirming 128-denominator convex blend, exact offset+dynamic variance split, and positive L1 sign-cancellation gain
- Formalized 20 Init-only Lean 4.36.0 theorems including ensemble_simplex_sum_128, two_step_mse_offset_dyn_decomp, and kd_loss_convex_upper (ALL_ZERO_BAD)
