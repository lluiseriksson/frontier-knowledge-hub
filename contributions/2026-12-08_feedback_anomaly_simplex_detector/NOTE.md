# Dynamic Feedback-Guided Anomaly Detection under Adaptive Threats (`arXiv:2612.11099`)

- **Cycle:** `#1964` | **Contrib:** `#18475` | **Sweep:** `#19971`
- **Opportunity ID:** `OPP-2026-12-08-20001`
- **Domain:** `Machine Learning & Adversarial Anomaly Detection (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_feedback_anomaly_simplex_detector.py`](./verify_feedback_anomaly_simplex_detector.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=a5fcd451e90df1054cd762417cc0b3d87aaf969aabd85f8555f88705cbf87a0d`
- **Lean 4.36.0 Module:** [`lean/FeedbackAnomalySimplexDetector.lean`](./lean/FeedbackAnomalySimplexDetector.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Combines probability-simplex ensembles s_t(x) = w_t^T c(x) with pairwise ranking losses, feedback centroids Gamma_mean(M_t), and nonnegative adaptive similarity bonuses.

- Verified 32 exact-Q simplex convex hulls, centroid translation equivariance, L2 strong convexity midpoints, and cosine bonus monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including adaptiveScore_ge_base, posPart_ge_self, and pairwiseContrast_shift (ALL_ZERO_BAD)
