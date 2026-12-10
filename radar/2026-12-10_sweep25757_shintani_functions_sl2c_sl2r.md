# Sweep #25757 — Shintani functions on (SL_2(C),SL_2(R)) and their application (`arXiv:2612.09683`, Cycle #2856)

- **Date:** 2026-12-10
- **Paper:** *Shintani functions on (SL_2(C),SL_2(R)) and their application*, `arXiv:2612.09683` (`Representation Theory & Automorphic Forms, Shintani Functions (math.RT)`)
- **Contribution:** [#23246 — `contributions/2026-12-10_shintani_functions_sl2c_sl2r/NOTE.md`](../contributions/2026-12-10_shintani_functions_sl2c_sl2r/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25662` | **Verifier SHA-256:** `b3b9c85408e57a0b551865596d836a952674bba30b01fed4e372d5d6c67b13f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_shintani_sl2.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShintaniSL2CSL2R.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering holomorphic Casimir splitting, finite-dimensional (m, q) parities, su(2) weight ladder, and Jacobi radial polynomial coefficients
- Formalized 20 Init-only Lean 4.36.0 theorems including casimir_plus_factors, casimir_minus_factors, and su2_casimir_constant_across_weights (ALL_ZERO_BAD)
