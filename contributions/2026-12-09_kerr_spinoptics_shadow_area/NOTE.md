# Spinoptics and the effective shadow area of a Kerr black hole (`arXiv:2612.10758`)

- **Cycle:** `#2440` | **Contrib:** `#20566` | **Sweep:** `#22672`
- **Opportunity ID:** `OPP-2026-12-09-22262`
- **Domain:** `Kerr Black Hole Spinoptics & Shadow Asymmetry (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_kerr_spinoptics_shadow_area.py`](./verify_kerr_spinoptics_shadow_area.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2ae98d14d797a882149a8c30f607c09faeb22e2d9f9bf9484741c57308835453`
- **Lean 4.36.0 Module:** [`lean/KerrSpinopticsShadowArea.lean`](./lean/KerrSpinopticsShadowArea.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies helicity shadow asymmetry |Sigma_o| <= Sigma_avg, partial-wave spin weighting, and cos(i) inclination scaling.

- Verified 3 exact-Q spin-asymmetry envelope, partial-wave weight monotonicity, and weak-coupling inclination checks
- Formalized 20 Init-only Lean 4.36.0 theorems including avg_plus_asym, asym_le_avg, and weight_num_ge_schwarzschild (ALL_ZERO_BAD)
