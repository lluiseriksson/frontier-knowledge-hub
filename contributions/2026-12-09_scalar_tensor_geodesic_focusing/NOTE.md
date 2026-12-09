# Geodesic focusing and signal delays in scalar-tensor effective field theory (`arXiv:2612.10276`)

- **Cycle:** `#2632` | **Contrib:** `#21867` | **Sweep:** `#24198`
- **Opportunity ID:** `OPP-2026-12-09-24103`
- **Domain:** `General Relativity and Quantum Cosmology (gr-qc, hep-th)`
- **Python Verifier (`-W error`):** [`verify_scalar_tensor_geodesic_focusing.py`](./verify_scalar_tensor_geodesic_focusing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=40482c758d4e756a9db4fdaed9955cd4040e9051dcd7fa8f643fc6dcb0fa9798`
- **Lean 4.36.0 Module:** [`lean/ScalarTensorGeodesicFocusing.lean`](./lean/ScalarTensorGeodesicFocusing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Raychaudhuri null focusing t2 <= t1 under NEC & zero vorticity, tidal Ricci trace additivity, and Jacobi index threshold R_crit = 6.

- Verified 3 exact-Q Raychaudhuri focusing drop, tidal Ricci sum R_vv = 1, and piecewise tent conjugate-point threshold (R_crit = 6) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including raychaudhuri_focusing_drop, raychaudhuri_strict_focusing, and conjugate_index_form_antitone_in_dim (ALL_ZERO_BAD)
