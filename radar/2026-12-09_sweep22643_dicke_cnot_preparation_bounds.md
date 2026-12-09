# Sweep #22643 — Entanglement-aware Quantum States Preparation via Local-Unitary Normalization and Graph Search (`arXiv:2612.10810`, Cycle #2411)

- **Date:** 2026-12-09
- **Paper:** *Entanglement-aware Quantum States Preparation via Local-Unitary Normalization and Graph Search*, `arXiv:2612.10810` (`Quantum State Preparation CNOT Lower Bounds & Tensor Rank (quant-ph)`)
- **Contribution:** [#20537 — `contributions/2026-12-09_dicke_cnot_preparation_bounds/NOTE.md`](../contributions/2026-12-09_dicke_cnot_preparation_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22233` | **Verifier SHA-256:** `04b7b3839ce63a71c2b21eef75888599d89a2604b7c2f5b5d9b2bb308e3b0bca`
- **Verification:** **CLEAN PASS** — `python -W error verify_dicke_cnot_preparation_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DickeCnotPreparationBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Dicke |D_1^n> CNOT ceiling bounds, rank-1 tensor minor determinant zeroing, and LU Gram trace invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including tightAboveConn_eq, dickeGap14_beats_conn, and sliceDet_product (ALL_ZERO_BAD)
