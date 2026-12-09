# Sweep #22169 — Hadroquarkonium recalibrated: data-driven polarizabilities and the psi(2S) pentaquark and tetraquark states (`arXiv:2612.10863`, Cycle #2382)

- **Date:** 2026-12-09
- **Paper:** *Hadroquarkonium recalibrated: data-driven polarizabilities and the psi(2S) pentaquark and tetraquark states*, `arXiv:2612.10863` (`Hadroquarkonium QCD Trace Anomaly & Chromoelectric Sum Rules (hep-ph, hep-ex, hep-lat, nucl-th)`)
- **Contribution:** [#20118 — `contributions/2026-12-09_hadroquarkonium_trace_anomaly/NOTE.md`](../contributions/2026-12-09_hadroquarkonium_trace_anomaly/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22199` | **Verifier SHA-256:** `1a95b886845a965c9d1035bd9557b21a8e6ed8620bc3530c3730ac5c764208c7`
- **Verification:** **CLEAN PASS** — `python -W error verify_hadroquarkonium_trace_anomaly.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HadroquarkoniumTraceAnomaly.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q chromoelectric split, data-driven hadroquarkonium volume integral sum rule, and gluon trace anomaly checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chromo_eSq_split, fieldDiag2_le_2eSq, and effPotInt_strict_bound (ALL_ZERO_BAD)
