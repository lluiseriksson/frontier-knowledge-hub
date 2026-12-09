# Loop-Trace Estimators for Multipoint Space-Time Correlations in Quantum Monte Carlo (`arXiv:2612.10392`)

- **Cycle:** `#2592` | **Contrib:** `#21482` | **Sweep:** `#23713`
- **Opportunity ID:** `OPP-2026-12-09-23618`
- **Domain:** `Quantum Monte Carlo, SU(2) Spin Rotations & Loop-Trace Estimators (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_qmc_loop_trace_spin_rotation.py`](./verify_qmc_loop_trace_spin_rotation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ba53ec9081c9c5f004cb2fe6a71498882691ef8d95d71deea9d4eceb9e88f6d2`
- **Lean 4.36.0 Module:** [`lean/QmcLoopTraceSpinRotation.lean`](./lean/QmcLoopTraceSpinRotation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Pythagorean SU(2) rotation unitarity c^2+s^2||n||^2=1, traceless pi-flip Pauli operator, and cyclic 2x2 matrix trace invariance.

- Verified 3 exact-Q SU(2) unitarity, theta=pi tracelessness, and cyclic 2x2 trace invariance (91/60) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including matrix_trace_cyclic, su2_norm_nonneg, and double_angle_le_unit (ALL_ZERO_BAD)
