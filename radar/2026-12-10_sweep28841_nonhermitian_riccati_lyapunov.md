# Sweep #28841 — Disorder-enhanced localization lengths in non-Hermitian random lattices (`arXiv:2612.08563`, Cycle #3270)

- **Date:** 2026-12-10
- **Paper:** *Disorder-enhanced localization lengths in non-Hermitian random lattices*, `arXiv:2612.08563` (`Disordered Systems and Neural Networks (cond-mat.dis-nn)`)
- **Contribution:** [#25855 — `contributions/2026-12-10_nonhermitian_riccati_lyapunov/NOTE.md`](../contributions/2026-12-10_nonhermitian_riccati_lyapunov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28746` | **Verifier SHA-256:** `35e7998d9da285a45c1ee7fb5149e27961ddd0be1fc9a9c76cc65f56e598623b`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonhermitian_riccati_lyapunov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonhermitianRiccatiLyapunov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q non-Hermitian lattice suites confirming Riccati continued fractions, weak-disorder Lyapunov decrease -1/40, and 4th-order moment contrast
- Formalized 20 Init-only Lean 4.36.0 theorems including spectrum_outside_band_pos, fourth_power_denom_pos, and lyapunov_decrease_sign (ALL_ZERO_BAD)
