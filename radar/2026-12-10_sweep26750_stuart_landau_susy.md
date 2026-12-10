# Sweep #26750 — Supersymmetric Structure of the Stochastic Stuart-Landau Oscillator (`arXiv:2612.09433`, Cycle #2959)

- **Date:** 2026-12-10
- **Paper:** *Supersymmetric Structure of the Stochastic Stuart-Landau Oscillator*, `arXiv:2612.09433` (`High Energy Theory, Mathematical Physics & Quantum Physics (hep-th; math-ph; quant-ph)`)
- **Contribution:** [#24104 — `contributions/2026-12-10_stuart_landau_susy/NOTE.md`](../contributions/2026-12-10_stuart_landau_susy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26655` | **Verifier SHA-256:** `5b422592acdc92969f464347347c0f7710a9cacf73292ea14afd8cabeff2dab3`
- **Verification:** **CLEAN PASS** — `python -W error verify_stuart_landau_susy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StuartLandauSUSY.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering radial drift projection, Mexican-hat quartic potential global minimum -a^4/4, and inner/outer radial sign dynamics
- Formalized 20 Init-only Lean 4.36.0 theorems including stuart_landau_radial_drift, mexican_hat_complete_square, and mexican_hat_minimum_bound (ALL_ZERO_BAD)
