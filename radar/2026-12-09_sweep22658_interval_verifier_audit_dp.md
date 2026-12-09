# Sweep #22658 — How Much Should a Verifier Read at Once? Reliability-Aware Interval Search for Errors in Long Reasoning Traces (`arXiv:2612.10782`, Cycle #2426)

- **Date:** 2026-12-09
- **Paper:** *How Much Should a Verifier Read at Once? Reliability-Aware Interval Search for Errors in Long Reasoning Traces*, `arXiv:2612.10782` (`Noisy-Channel Interval Audit DP for Reasoning Traces (cs.CL)`)
- **Contribution:** [#20552 — `contributions/2026-12-09_interval_verifier_audit_dp/NOTE.md`](../contributions/2026-12-09_interval_verifier_audit_dp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22248` | **Verifier SHA-256:** `555fd4072a6f78c2376ada17491ea75112b1c33107bbe9298f6a0f0bc4b8cc95`
- **Verification:** **CLEAN PASS** — `python -W error verify_interval_verifier_audit_dp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IntervalVerifierAuditDp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q channel calibration gap, interval audit cost linearity, and DP split dominance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cal_gap_tp_tn_sum, audit_cost_q_diff, and dp_cap_ge_cost (ALL_ZERO_BAD)
