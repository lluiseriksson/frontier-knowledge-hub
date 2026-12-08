# Sweep #19971 — Dynamic Feedback-Guided Anomaly Detection under Adaptive Threats (`arXiv:2612.11099`, Cycle #1964)

- **Date:** 2026-12-08
- **Paper:** *Dynamic Feedback-Guided Anomaly Detection under Adaptive Threats*, `arXiv:2612.11099` (`Machine Learning & Adversarial Anomaly Detection (cs.LG)`)
- **Contribution:** [#18475 — `contributions/2026-12-08_feedback_anomaly_simplex_detector/NOTE.md`](../contributions/2026-12-08_feedback_anomaly_simplex_detector/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20001` | **Verifier SHA-256:** `a5fcd451e90df1054cd762417cc0b3d87aaf969aabd85f8555f88705cbf87a0d`
- **Verification:** **CLEAN PASS** — `python -W error verify_feedback_anomaly_simplex_detector.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FeedbackAnomalySimplexDetector.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 32 exact-Q simplex convex hulls, centroid translation equivariance, L2 strong convexity midpoints, and cosine bonus monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including adaptiveScore_ge_base, posPart_ge_self, and pairwiseContrast_shift (ALL_ZERO_BAD)
