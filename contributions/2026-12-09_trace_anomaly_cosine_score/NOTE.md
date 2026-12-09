# TRACE: Training-Free Visual Anomaly Detection and Root-Cause Explanation for Multivariate Time Series (`arXiv:2612.10987`)

- **Cycle:** `#2332` | **Contrib:** `#19678` | **Sweep:** `#21674`
- **Opportunity ID:** `OPP-2026-12-09-21704`
- **Domain:** `Time-Series Visual Anomaly Detection (cs.CV, cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_trace_anomaly_cosine_score.py`](./verify_trace_anomaly_cosine_score.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=762dbadf82da2abbc513b9fd1ca229e614ee91c111f2aa086663451ccb8fe449`
- **Lean 4.36.0 Module:** [`lean/TraceAnomalyCosineScore.lean`](./lean/TraceAnomalyCosineScore.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unit-sphere Cauchy-Schwarz cosine bounds -1 <= p.q <= 1 and anomaly score normalization a_i = (1 - max_q p.q)/2 in [0, 1].

- Verified 3 exact-Q Pythagorean unit-circle anomaly detectors confirming a_i in [0, 1] and exact zero score on matching bank vectors
- Formalized 20 Init-only Lean 4.36.0 theorems including unit_dot_le_one, trace_anomNum_unit_nonneg, and trace_anomNum_unit_le_two (ALL_ZERO_BAD)
