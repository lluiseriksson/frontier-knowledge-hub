# Sweep #25240 — Matrices with prescribed boundaries of their numerical ranges and sinusoidal spirals (`arXiv:2612.09900`, Cycle #2784)

- **Date:** 2026-12-09
- **Paper:** *Matrices with prescribed boundaries of their numerical ranges and sinusoidal spirals*, `arXiv:2612.09900` (`Operator Theory & Algebraic Curves, Numerical Ranges & Sinusoidal Spirals (math.FA, math.RA)`)
- **Contribution:** [#22804 — `contributions/2026-12-09_numerical_range_sinusoidal_spirals/NOTE.md`](../contributions/2026-12-09_numerical_range_sinusoidal_spirals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25145` | **Verifier SHA-256:** `4127f547f633f0651901855f2097cb03a8eb3e5c2a13ce6775116f0b4a2f25ca`
- **Verification:** **CLEAN PASS** — `python -W error verify_numerical_range_spirals.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NumericalRangeSpirals.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering sinusoidal spiral involution D(D(q))=q, Kippenhahn determinant vanishing on rational circle pts, and 3x3 Jordan M^3 = M/2
- Formalized 20 Init-only Lean 4.36.0 theorems including spiralDual_involutive_den, kippenhahnDet2_unit_circle, and jordan3MinPoly_odd (ALL_ZERO_BAD)
