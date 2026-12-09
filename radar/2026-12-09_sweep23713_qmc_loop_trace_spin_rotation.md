# Sweep #23713 — Loop-Trace Estimators for Multipoint Space-Time Correlations in Quantum Monte Carlo (`arXiv:2612.10392`, Cycle #2592)

- **Date:** 2026-12-09
- **Paper:** *Loop-Trace Estimators for Multipoint Space-Time Correlations in Quantum Monte Carlo*, `arXiv:2612.10392` (`Quantum Monte Carlo, SU(2) Spin Rotations & Loop-Trace Estimators (cond-mat.str-el)`)
- **Contribution:** [#21482 — `contributions/2026-12-09_qmc_loop_trace_spin_rotation/NOTE.md`](../contributions/2026-12-09_qmc_loop_trace_spin_rotation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23618` | **Verifier SHA-256:** `ba53ec9081c9c5f004cb2fe6a71498882691ef8d95d71deea9d4eceb9e88f6d2`
- **Verification:** **CLEAN PASS** — `python -W error verify_qmc_loop_trace_spin_rotation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QmcLoopTraceSpinRotation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SU(2) unitarity, theta=pi tracelessness, and cyclic 2x2 trace invariance (91/60) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including matrix_trace_cyclic, su2_norm_nonneg, and double_angle_le_unit (ALL_ZERO_BAD)
