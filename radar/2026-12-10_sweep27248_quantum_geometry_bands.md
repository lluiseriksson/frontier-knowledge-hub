# Sweep #27248 — From Two-Band Topology to Single-Band Quantum Geometry (`arXiv:2612.09304`, Cycle #3012)

- **Date:** 2026-12-10
- **Paper:** *From Two-Band Topology to Single-Band Quantum Geometry*, `arXiv:2612.09304` (`Condensed Matter & Quantum Geometry (cond-mat.mes-hall)`)
- **Contribution:** [#24527 — `contributions/2026-12-10_quantum_geometry_bands/NOTE.md`](../contributions/2026-12-10_quantum_geometry_bands/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27153` | **Verifier SHA-256:** `b43ebfa906c71fc6dc63555e01460623b72e60ac5e62631640487a59ff8559f9`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_geometry.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumGeometryBands.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 2-band complex QGT Berry-metric bounds, AM-GM trace bounds, and chiral two-band Dirac metric equality
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_one_mode_qgt_id, amgm_metric_trace, and bj_implies_cm_sq (ALL_ZERO_BAD)
