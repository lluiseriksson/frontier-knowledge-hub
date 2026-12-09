# Sweep #22645 — Asymptotic Geometry and Rigidity of Periodic Translating Solitons (`arXiv:2612.10807`, Cycle #2413)

- **Date:** 2026-12-09
- **Paper:** *Asymptotic Geometry and Rigidity of Periodic Translating Solitons*, `arXiv:2612.10807` (`Translating Solitons & Cylindrical Helical Surface Geometry (math.DG)`)
- **Contribution:** [#20539 — `contributions/2026-12-09_helical_translator_metric/NOTE.md`](../contributions/2026-12-09_helical_translator_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22235` | **Verifier SHA-256:** `53e5acb1c985d44c0b049767f8ed9805c052f8b454546e5cff1c9725bd91c903`
- **Verification:** **CLEAN PASS** — `python -W error verify_helical_translator_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HelicalTranslatorMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q helical metric determinant cancellation, cylindrical orthonormal frame, and translator curvature |H| <= 1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including metricDet_exact, metricDet_ge_one, and gram_cs_ineq (ALL_ZERO_BAD)
