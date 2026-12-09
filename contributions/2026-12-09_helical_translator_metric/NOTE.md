# Asymptotic Geometry and Rigidity of Periodic Translating Solitons (`arXiv:2612.10807`)

- **Cycle:** `#2413` | **Contrib:** `#20539` | **Sweep:** `#22645`
- **Opportunity ID:** `OPP-2026-12-09-22235`
- **Domain:** `Translating Solitons & Cylindrical Helical Surface Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_helical_translator_metric.py`](./verify_helical_translator_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=53e5acb1c985d44c0b049767f8ed9805c052f8b454546e5cff1c9725bd91c903`
- **Lean 4.36.0 Module:** [`lean/HelicalTranslatorMetric.lean`](./lean/HelicalTranslatorMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact cylindrical helical metric determinant g11*g22 - g12^2 = 1 + r^2*(Theta_r^2 + Theta_z^2) >= 1 and Cauchy-Schwarz Gram bound.

- Verified 3 exact-Q helical metric determinant cancellation, cylindrical orthonormal frame, and translator curvature |H| <= 1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including metricDet_exact, metricDet_ge_one, and gram_cs_ineq (ALL_ZERO_BAD)
