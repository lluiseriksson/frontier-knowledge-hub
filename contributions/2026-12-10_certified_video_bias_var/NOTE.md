# A Cost-Neutral Bias--Variance Score for Certified Video Restoration (`arXiv:2612.08891`)

- **Cycle:** `#3163` | **Contrib:** `#25418` | **Sweep:** `#28289`
- **Opportunity ID:** `OPP-2026-12-10-28194`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_certified_video_bias_var.py`](./verify_certified_video_bias_var.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3e8aaf9ab4b8e49803700ddae3952f3270b768506ee69fa6cd38a4bc550a79bf`
- **Lean 4.36.0 Module:** [`CertifiedVideoBiasVar.lean`](./CertifiedVideoBiasVar.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite-sample conformal coverage sandwich 1-alpha <= k/(N_1+1) <= 1-alpha+1/(N_1+1) eq:coverage, nullspace projector idempotence eq:projector, bias-variance decomposition eq:biasvar, and bias lower bound prop:mechanism.

- Verified 3 exact-Q conformal video restoration suites confirming finite-sample quantile coverage, P_null^2 = P_null projection, exact centered MSE bias-variance split, and mechanism lower bound
- Formalized 20 Init-only Lean 4.36.0 theorems including symmetric_bias_variance_split, conformal_coverage_lower_cleared, and score_denominator_pos (ALL_ZERO_BAD)
