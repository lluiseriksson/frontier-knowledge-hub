# Dual-distance optimization for geographically and temporally neural network weighted regression in surface-ocean pCO2 prediction (`arXiv:2612.11400`)

- **Cycle:** `#2157` | **Contrib:** `#18823` | **Sweep:** `#20609`
- **Opportunity ID:** `OPP-2026-12-08-20639`
- **Domain:** `Geotemporal Neural Regression & Ocean Biogeochemistry (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_dual_distance_phase_trend.py`](./verify_dual_distance_phase_trend.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bae69b2da27459e5b56601cd1960528b8ea773fb87fd9af8b3275da4437e8f2d`
- **Lean 4.36.0 Module:** [`lean/DualDistancePhaseTrend.lean`](./lean/DualDistancePhaseTrend.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies temporal trend distance metric triangle inequality, shift invariance, and unit-circle Pythagorean phase chord bounds.

- Verified 3 exact-Q temporal metric triples and rational Pythagorean phase circle chord distances within [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including trendGap_triangle, trendGap_eq_zero_iff_eq, and phaseChordSq_symm (ALL_ZERO_BAD)
