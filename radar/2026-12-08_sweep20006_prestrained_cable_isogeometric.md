# Sweep #20006 — A hyperelastic isogeometric formulation for prestrained cables: Application to chordae tendineae in heart valve dynamics (`arXiv:2612.11593`, Cycle #1999)

- **Date:** 2026-12-08
- **Paper:** *A hyperelastic isogeometric formulation for prestrained cables: Application to chordae tendineae in heart valve dynamics*, `arXiv:2612.11593` (`Computational Biomechanics & Isogeometric Analysis (math.NA)`)
- **Contribution:** [#18510 — `contributions/2026-12-08_prestrained_cable_isogeometric/NOTE.md`](../contributions/2026-12-08_prestrained_cable_isogeometric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20036` | **Verifier SHA-256:** `a1ec126c2b334a386cf6e8ca3a8ca7e2bc132bd7388f22d4ce8f9776e35f6962`
- **Verification:** **CLEAN PASS** — `python -W error verify_prestrained_cable_isogeometric.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrestrainedCableIsogeometric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q isochoric invariant cubic factorizations, 3D fiber metric variations, and positive geometric stiffness expansions
- Formalized 20 Init-only Lean 4.36.0 theorems including neoHookean_cubic_expand, neoHookeanSurplusNum_nonneg, and geomStiffIntegrand_nonneg (ALL_ZERO_BAD)
