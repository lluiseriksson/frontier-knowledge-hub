# Sweep #27828 — A Coercive Reformulation and Trust-Region Newton Method for the Largest C-Eigenvalue of Piezoelectric-Type Tensors (`arXiv:2612.08924`, Cycle #3147)

- **Date:** 2026-12-10
- **Paper:** *A Coercive Reformulation and Trust-Region Newton Method for the Largest C-Eigenvalue of Piezoelectric-Type Tensors*, `arXiv:2612.08924` (`Optimization and Control (math.OC)`)
- **Contribution:** [#25037 — `contributions/2026-12-10_piezoelectric_c_eigenvalue/NOTE.md`](../contributions/2026-12-10_piezoelectric_c_eigenvalue/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27733` | **Verifier SHA-256:** `23348e744a68fae8007c8702b86924d561c370c7e75b0257f304355d6b20678e`
- **Verification:** **CLEAN PASS** — `python -W error verify_piezoelectric_c_eigenvalue.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PiezoelectricCEigenvalue.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q piezoelectric-tensor suites confirming rationalized Phi = -lambda^4/12, zero stationarity residual, and explicit 2x2x2 Euler homogeneity 3*A u v v
- Formalized 20 Init-only Lean 4.36.0 theorems including cleared_c_eigen_energy, optimal_uv_norm_partition, and coercive_quartic_minus_cubic (ALL_ZERO_BAD)
