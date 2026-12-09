# How Much Should a Verifier Read at Once? Reliability-Aware Interval Search for Errors in Long Reasoning Traces (`arXiv:2612.10782`)

- **Cycle:** `#2426` | **Contrib:** `#20552` | **Sweep:** `#22658`
- **Opportunity ID:** `OPP-2026-12-09-22248`
- **Domain:** `Noisy-Channel Interval Audit DP for Reasoning Traces (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_interval_verifier_audit_dp.py`](./verify_interval_verifier_audit_dp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=555fd4072a6f78c2376ada17491ea75112b1c33107bbe9298f6a0f0bc4b8cc95`
- **Lean 4.36.0 Module:** [`lean/IntervalVerifierAuditDp.lean`](./lean/IntervalVerifierAuditDp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies noisy-channel calibration gap 1 - alpha - beta > 0, linear audit cost sensitivity, and Bellman DP split envelope.

- Verified 3 exact-Q channel calibration gap, interval audit cost linearity, and DP split dominance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cal_gap_tp_tn_sum, audit_cost_q_diff, and dp_cap_ge_cost (ALL_ZERO_BAD)
