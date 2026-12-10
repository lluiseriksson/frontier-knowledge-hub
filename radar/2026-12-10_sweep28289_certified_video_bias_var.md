# Sweep #28289 — A Cost-Neutral Bias--Variance Score for Certified Video Restoration (`arXiv:2612.08891`, Cycle #3163)

- **Date:** 2026-12-10
- **Paper:** *A Cost-Neutral Bias--Variance Score for Certified Video Restoration*, `arXiv:2612.08891` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#25418 — `contributions/2026-12-10_certified_video_bias_var/NOTE.md`](../contributions/2026-12-10_certified_video_bias_var/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28194` | **Verifier SHA-256:** `3e8aaf9ab4b8e49803700ddae3952f3270b768506ee69fa6cd38a4bc550a79bf`
- **Verification:** **CLEAN PASS** — `python -W error verify_certified_video_bias_var.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CertifiedVideoBiasVar.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conformal video restoration suites confirming finite-sample quantile coverage, P_null^2 = P_null projection, exact centered MSE bias-variance split, and mechanism lower bound
- Formalized 20 Init-only Lean 4.36.0 theorems including symmetric_bias_variance_split, conformal_coverage_lower_cleared, and score_denominator_pos (ALL_ZERO_BAD)
