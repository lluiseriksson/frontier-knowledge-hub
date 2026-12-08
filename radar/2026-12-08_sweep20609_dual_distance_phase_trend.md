# Sweep #20609 — Dual-distance optimization for geographically and temporally neural network weighted regression in surface-ocean pCO2 prediction (`arXiv:2612.11400`, Cycle #2157)

- **Date:** 2026-12-08
- **Paper:** *Dual-distance optimization for geographically and temporally neural network weighted regression in surface-ocean pCO2 prediction*, `arXiv:2612.11400` (`Geotemporal Neural Regression & Ocean Biogeochemistry (cs.LG)`)
- **Contribution:** [#18823 — `contributions/2026-12-08_dual_distance_phase_trend/NOTE.md`](../contributions/2026-12-08_dual_distance_phase_trend/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20639` | **Verifier SHA-256:** `bae69b2da27459e5b56601cd1960528b8ea773fb87fd9af8b3275da4437e8f2d`
- **Verification:** **CLEAN PASS** — `python -W error verify_dual_distance_phase_trend.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DualDistancePhaseTrend.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q temporal metric triples and rational Pythagorean phase circle chord distances within [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including trendGap_triangle, trendGap_eq_zero_iff_eq, and phaseChordSq_symm (ALL_ZERO_BAD)
