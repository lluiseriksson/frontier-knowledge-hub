# Exact Hessian-Commutant Learning of Orthogonal Multi-Head Softmax Attention (`arXiv:2612.11244`)

- **Cycle:** `#1881` | **Contrib:** `#18392` | **Sweep:** `#19888`
- **Opportunity ID:** `OPP-2026-12-08-19918`
- **Domain:** `Deep Learning Theory & Commutant Algebras (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_hessian_commutant_softmax_attention.py`](./verify_hessian_commutant_softmax_attention.py) — `CHECKS=24`, `OVERALL: ALL PASS`, `CERT_SHA256=0033faff1c35deb020fe517e91868eab2bea7c51208bb9ad65cab14908253de1`
- **Lean 4.36.0 Module:** [`lean/HessianCommutantSoftmaxAttention.lean`](./lean/HessianCommutantSoftmaxAttention.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Decomposes orthogonal softmax pullback Hessians M_j into rank-2 head blocks, isolates exact spectral commutants C(M), and separates H heads via R_H=(H-1) C(H,2).

- Verified exact Q 4x4 2-head Hessian orthogonality P_1 M_j P_2 = 0, commutant invariance C(M)={c1 P1 + c2 P2}, cross-block non-commutativity, and H=3 moment separation
- Formalized 20 Init-only Lean 4.36.0 theorems for moment separation threshold R_H=(H-1)C(H,2), rank-2 generator symmetry, and query call bounds (ALL_ZERO_BAD)
