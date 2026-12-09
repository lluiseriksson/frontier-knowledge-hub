# Sweep #22132 — Geometric Discriminating and Identifying Codes Revisited: Unit Intervals Are in RP (`arXiv:2612.10947`, Cycle #2345)

- **Date:** 2026-12-09
- **Paper:** *Geometric Discriminating and Identifying Codes Revisited: Unit Intervals Are in RP*, `arXiv:2612.10947` (`Geometric Identifying & Discriminating Codes on Unit Intervals (cs.CG, cs.CC)`)
- **Contribution:** [#20081 — `contributions/2026-12-09_unit_interval_diag_trace/NOTE.md`](../contributions/2026-12-09_unit_interval_diag_trace/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22162` | **Verifier SHA-256:** `c7ad420d0173afbdd2d2df3b9158b212ac160b1b8d3e225e5430b837994747f4`
- **Verification:** **CLEAN PASS** — `python -W error verify_unit_interval_diag_trace.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UnitIntervalDiagTrace.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q unit-interval diagonal trace and separating-code cover instances confirming [a,b] enclosure in [0,1] length
- Formalized 20 Init-only Lean 4.36.0 theorems including diagTrace_exact, diagLen_shift_invariance, and sepCode_pigeonhole (ALL_ZERO_BAD)
