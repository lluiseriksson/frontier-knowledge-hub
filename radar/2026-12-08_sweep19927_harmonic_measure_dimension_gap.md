# Sweep #19927 — A dimension-independent gap for harmonic measure (`arXiv:2612.11001`, Cycle #1920)

- **Date:** 2026-12-08
- **Paper:** *A dimension-independent gap for harmonic measure*, `arXiv:2612.11001` (`Harmonic Analysis & Geometric Measure Theory (math.CA)`)
- **Contribution:** [#18431 — `contributions/2026-12-08_harmonic_measure_dimension_gap/NOTE.md`](../contributions/2026-12-08_harmonic_measure_dimension_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19957` | **Verifier SHA-256:** `9ac5692f55eba10732a93f256b243521d21b2ba007aecea053052faffe13c3ec`
- **Verification:** **CLEAN PASS** — `python -W error verify_harmonic_measure_dimension_gap.py` -> `CHECKS=431`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HarmonicMeasureDimensionGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 431 exact-Q parabolic entropy gap identities (recovering 25/11 at m=2, u=1/2) and e^{-2} Taylor brackets for quadratic root bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for 3D gap hierarchy, denominator positivity, gap threshold characterization, and quadratic root localization (ALL_ZERO_BAD)
