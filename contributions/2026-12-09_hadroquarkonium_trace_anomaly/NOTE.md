# Hadroquarkonium recalibrated: data-driven polarizabilities and the psi(2S) pentaquark and tetraquark states (`arXiv:2612.10863`)

- **Cycle:** `#2382` | **Contrib:** `#20118` | **Sweep:** `#22169`
- **Opportunity ID:** `OPP-2026-12-09-22199`
- **Domain:** `Hadroquarkonium QCD Trace Anomaly & Chromoelectric Sum Rules (hep-ph, hep-ex, hep-lat, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_hadroquarkonium_trace_anomaly.py`](./verify_hadroquarkonium_trace_anomaly.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1a95b886845a965c9d1035bd9557b21a8e6ed8620bc3530c3730ac5c764208c7`
- **Lean 4.36.0 Module:** [`lean/HadroquarkoniumTraceAnomaly.lean`](./lean/HadroquarkoniumTraceAnomaly.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies chromoelectric energy split (E^2-B^2)+(E^2+B^2) = 2*E^2, attractive hadroquarkonium potential sum rule, and trace-anomaly mass positivity.

- Verified 3 exact-Q chromoelectric split, data-driven hadroquarkonium volume integral sum rule, and gluon trace anomaly checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chromo_eSq_split, fieldDiag2_le_2eSq, and effPotInt_strict_bound (ALL_ZERO_BAD)
