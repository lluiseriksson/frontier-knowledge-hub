# Geometric Discriminating and Identifying Codes Revisited: Unit Intervals Are in RP (`arXiv:2612.10947`)

- **Cycle:** `#2345` | **Contrib:** `#20081` | **Sweep:** `#22132`
- **Opportunity ID:** `OPP-2026-12-09-22162`
- **Domain:** `Geometric Identifying & Discriminating Codes on Unit Intervals (cs.CG, cs.CC)`
- **Python Verifier (`-W error`):** [`verify_unit_interval_diag_trace.py`](./verify_unit_interval_diag_trace.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c7ad420d0173afbdd2d2df3b9158b212ac160b1b8d3e225e5430b837994747f4`
- **Lean 4.36.0 Module:** [`lean/UnitIntervalDiagTrace.lean`](./lean/UnitIntervalDiagTrace.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unit-interval 2-diagonal intersection trace [max(a,b-1), min(a+1,b)], shift invariance, and separating-code pigeonhole cover bound.

- Verified 3 exact-Q unit-interval diagonal trace and separating-code cover instances confirming [a,b] enclosure in [0,1] length
- Formalized 20 Init-only Lean 4.36.0 theorems including diagTrace_exact, diagLen_shift_invariance, and sepCode_pigeonhole (ALL_ZERO_BAD)
