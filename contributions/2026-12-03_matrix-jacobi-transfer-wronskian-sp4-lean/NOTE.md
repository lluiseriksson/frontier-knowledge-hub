# Quantum Dynamics of Matrix-Valued Jacobi Operators: Constructive Lean 4 Universal 2x2 Block-Jacobi Wronskian Conservation, Scalar SL_2 Unit Determinant & Zero-Axiom [] Sp(4) Kernel

- **Original Paper:** Bernardo Leal de Oliveira, Silas Luiz Carvalho, [arXiv:2612.03727](https://arxiv.org/abs/2612.03727)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7850d7eef1b7ab2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_matrix_jacobi_transfer_wronskian.py`](src/verify_matrix_jacobi_transfer_wronskian.py), [`lean/MatrixJacobiTransferWronskian.lean`](lean/MatrixJacobiTransferWronskian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bernardo Leal de Oliveira and Silas Luiz Carvalho ([arXiv:2612.03727](https://arxiv.org/abs/2612.03727), *Lower Bounds for the Quantum Dynamics of Matrix-Valued Jacobi Operators*) derive dynamical lower bounds for quantum transport governed by matrix-valued Jacobi operators via transfer-matrix analysis.

## Our Verified Contribution

1. **Universal 2x2 Symmetric Block-Jacobi Wronskian Conservation (`W_n = W_{n-1}` for arbitrary symmetric `V` and energy `E`), Universal Scalar `SL_2` Transfer Determinant `= 1` & Zero-Axiom `[]` `Sp(4)` Form Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact discrete Wronskian invariance for 2x2 matrix-valued Jacobi recurrences.
2. **5-Block `Sp(4, Z)` Transfer-Matrix Symplectic Conservation (`T_n^T J T_n = J` and `M^T J M = J`) & 5-Step Wronskian Audit (Python `0/0/0`):** certifies exact symplectic group closure and constant Wronskian.
