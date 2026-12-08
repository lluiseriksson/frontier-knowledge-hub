# A dimension-independent gap for harmonic measure (`arXiv:2612.11001`)

- **Cycle:** `#1920` | **Contrib:** `#18431` | **Sweep:** `#19927`
- **Opportunity ID:** `OPP-2026-12-08-19957`
- **Domain:** `Harmonic Analysis & Geometric Measure Theory (math.CA)`
- **Python Verifier (`-W error`):** [`verify_harmonic_measure_dimension_gap.py`](./verify_harmonic_measure_dimension_gap.py) — `CHECKS=431`, `OVERALL: ALL PASS`, `CERT_SHA256=9ac5692f55eba10732a93f256b243521d21b2ba007aecea053052faffe13c3ec`
- **Lean 4.36.0 Module:** [`lean/HarmonicMeasureDimensionGap.lean`](./lean/HarmonicMeasureDimensionGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves universal harmonic-measure dimension bounds D_3 < 102/49 < 25/11 < 7/3 and parabolic entropy parametrization D_d <= d - (C+theta)/(1+C+theta/2).

- Verified 431 exact-Q parabolic entropy gap identities (recovering 25/11 at m=2, u=1/2) and e^{-2} Taylor brackets for quadratic root bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for 3D gap hierarchy, denominator positivity, gap threshold characterization, and quadratic root localization (ALL_ZERO_BAD)
