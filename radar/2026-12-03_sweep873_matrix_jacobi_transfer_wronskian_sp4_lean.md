# Sweep #873 — Quantum Dynamics of Matrix-Valued Jacobi Operators: Constructive Lean 4 Universal 2x2 Block-Jacobi Wronskian Conservation, Scalar SL_2 Unit Determinant & Zero-Axiom [] Sp(4) Kernel (`arXiv:2612.03727`)

- **Date (UTC):** 2026-12-03T10:29:45Z
- **Original author(s):** Bernardo Leal de Oliveira, Silas Luiz Carvalho ([arXiv:2612.03727](https://arxiv.org/abs/2612.03727))
- **Contribution:** `contributions/2026-12-03_matrix-jacobi-transfer-wronskian-sp4-lean` (#843)
- **Verification:** Python `0/0/0` (`e7850d7eef1b7ab2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 2x2 Matrix-Jacobi Wronskian Conservation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `W_n = W_{n-1}` for all symmetric 2x2 potentials `V`.
  - **5-Block `Sp(4, Z)` Symplectic Transfer Product & Wronskian Audit (`0/0/0`):** verifies `M^T J M = J` and exact invariance.
