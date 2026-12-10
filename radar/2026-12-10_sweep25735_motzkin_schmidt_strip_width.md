# Sweep #25735 — On the Motzkin-Schmidt strip problem (`arXiv:2612.09811`, Cycle #2834)

- **Date:** 2026-12-10
- **Paper:** *On the Motzkin-Schmidt strip problem*, `arXiv:2612.09811` (`Discrete & Metric Geometry, Motzkin-Schmidt Strip Problem (math.CO, math.CA, math.MG)`)
- **Contribution:** [#23224 — `contributions/2026-12-10_motzkin_schmidt_strip_width/NOTE.md`](../contributions/2026-12-10_motzkin_schmidt_strip_width/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25640` | **Verifier SHA-256:** `ece1c417e429d48a4397fe5e65ba0fb1f0265be41ea467b600aa000fb8513279`
- **Verification:** **CLEAN PASS** — `python -W error verify_motzkin_schmidt_strip.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MotzkinSchmidtStrip.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Motzkin-Schmidt width/exponent ratios, exact slope determinant area factorization, and Markov stationary equations
- Formalized 20 Init-only Lean 4.36.0 theorems including signed_area_translation_invariant, mass_equation_cleared_denoms, and exponent_threshold_194_103 (ALL_ZERO_BAD)
