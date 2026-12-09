# Entanglement-aware Quantum States Preparation via Local-Unitary Normalization and Graph Search (`arXiv:2612.10810`)

- **Cycle:** `#2411` | **Contrib:** `#20537` | **Sweep:** `#22643`
- **Opportunity ID:** `OPP-2026-12-09-22233`
- **Domain:** `Quantum State Preparation CNOT Lower Bounds & Tensor Rank (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_dicke_cnot_preparation_bounds.py`](./verify_dicke_cnot_preparation_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=04b7b3839ce63a71c2b21eef75888599d89a2604b7c2f5b5d9b2bb308e3b0bca`
- **Lean 4.36.0 Module:** [`lean/DickeCnotPreparationBounds.lean`](./lean/DickeCnotPreparationBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Dicke state CNOT lower bound 14*C_n >= 15*n - 3 beating connectivity n-1, rank-1 slice minor zeroing, and Gram trace.

- Verified 3 exact-Q Dicke |D_1^n> CNOT ceiling bounds, rank-1 tensor minor determinant zeroing, and LU Gram trace invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including tightAboveConn_eq, dickeGap14_beats_conn, and sliceDet_product (ALL_ZERO_BAD)
