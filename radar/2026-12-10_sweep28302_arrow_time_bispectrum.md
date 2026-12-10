# Sweep #28302 — Arrow of Time beyond Additive Pair Statistics (`arXiv:2612.08868`, Cycle #3176)

- **Date:** 2026-12-10
- **Paper:** *Arrow of Time beyond Additive Pair Statistics*, `arXiv:2612.08868` (`Statistical Mechanics (cond-mat.stat-mech)`)
- **Contribution:** [#25431 — `contributions/2026-12-10_arrow_time_bispectrum/NOTE.md`](../contributions/2026-12-10_arrow_time_bispectrum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28207` | **Verifier SHA-256:** `0f27158cd0b07282eccdf5cffc119f0f2a3efc4c92c50d090f554ece7683eca5`
- **Verification:** **CLEAN PASS** — `python -W error verify_arrow_time_bispectrum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArrowTimeBispectrum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q non-equilibrium OU suites confirming precision inverse M, exact paper constants V_B = 8192/27 and I_3^- - I_A^- = 3326427/214748364800, and B_3 o R = -B_3
- Formalized 20 Init-only Lean 4.36.0 theorems including b3_antisym_time_reversal, variance_b_pos_when_diag_pos, and info_projection_orthogonality (ALL_ZERO_BAD)
