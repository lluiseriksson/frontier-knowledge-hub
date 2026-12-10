# A Coercive Reformulation and Trust-Region Newton Method for the Largest C-Eigenvalue of Piezoelectric-Type Tensors (`arXiv:2612.08924`)

- **Cycle:** `#3147` | **Contrib:** `#25037` | **Sweep:** `#27828`
- **Opportunity ID:** `OPP-2026-12-10-27733`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_piezoelectric_c_eigenvalue.py`](./verify_piezoelectric_c_eigenvalue.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=23348e744a68fae8007c8702b86924d561c370c7e75b0257f304355d6b20678e`
- **Lean 4.36.0 Module:** [`PiezoelectricCEigenvalue.lean`](./PiezoelectricCEigenvalue.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rationalized coercive reformulation energy Phi = -lambda^4/12 and stationarity prop1/eq 2.2-2.3, Euler degree-3 tensor gradient identity eq 2.1, and quartic coercivity growth.

- Verified 3 exact-Q piezoelectric-tensor suites confirming rationalized Phi = -lambda^4/12, zero stationarity residual, and explicit 2x2x2 Euler homogeneity 3*A u v v
- Formalized 20 Init-only Lean 4.36.0 theorems including cleared_c_eigen_energy, optimal_uv_norm_partition, and coercive_quartic_minus_cubic (ALL_ZERO_BAD)
