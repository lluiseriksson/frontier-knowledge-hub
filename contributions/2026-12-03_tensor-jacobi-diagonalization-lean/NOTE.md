# Greedy Approximate Tensor Diagonalization: Constructive Lean 4 Universal 2x2 Symmetric Jacobi-Slice Trace Invariance, Universal Greedy Diagonal-vs-Off-Diagonal Energy Gain Law & Zero-Axiom [] (3/5, 4/5) Kernel

- **Original Paper:** Anna Konstorum, Anna Ma, [arXiv:2612.02869](https://arxiv.org/abs/2612.02869)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`34594bbb96c952bb`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_tensor_jacobi_diagonalization.py`](src/verify_tensor_jacobi_diagonalization.py), [`lean/TensorJacobiDiagonalization.lean`](lean/TensorJacobiDiagonalization.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anna Konstorum and Anna Ma ([arXiv:2612.02869](https://arxiv.org/abs/2612.02869), *A greedy approach to approximate tensor diagonalization*) analyze Jacobi-type orthogonal diagonalization of 3rd-order symmetric tensors, proving off-superdiagonal energy non-increase and convergence of gain-greedy pair selection.

## Our Verified Contribution

1. **Universal 2x2 Symmetric Jacobi-Slice Trace Invariance (`c^2 + s^2 = D^2 -> a' + d' = D^2*(a + d)`), Universal Greedy Diagonal-Energy Gain Law (`diag_new - diag_old = off_old - off_new >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact orthogonal trace invariance and monotone superdiagonal energy gain.
2. **Exact-Q `(3/5, 4/5)` Jacobi Rotation Trace & Frobenius-Norm Invariance Audit (Python `0/0/0`):** certifies exact rational orthogonal invariance.
