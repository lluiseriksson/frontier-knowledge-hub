# Computation of Eigenvalues and Eigenvectors in Mesh Problems: Algorithms and Error Estimates (English Translation of the 1986 Russian Monograph): Constructive Lean 4 Universal Two-Level Quadratic Mesh-Refinement Decay proving per-level factor-4 error reduction `4 * e1 <= e0` and `4 * e2 <= e1` guarantees `16 * e2 <= e0`

- **Original Paper:** Andrew V. Knyazev, [arXiv:2612.00465](https://arxiv.org/abs/2612.00465)
- **Date (UTC):** 2026-12-04T12:06:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`574dd2f36c8139e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mesh_eig_err_est.py`](src/verify_mesh_eig_err_est.py), [`lean/MeshEigErrEst.lean`](lean/MeshEigErrEst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrew V. Knyazev ([arXiv:2612.00465](https://arxiv.org/abs/2612.00465), *Computation of Eigenvalues and Eigenvectors in Mesh Problems: Algorithms and Error Estimates (English Translation of the 1986 Russian Monograph)*) study Computation of Eigenvalues and Eigenvectors in Mesh Problems: Algorithms and Error Estimates (English Translation of the 1986 Russian Monograph).

## Our Verified Contribution

1. **Universal Two-Level Quadratic Mesh-Refinement Decay proving per-level factor-4 error reduction `4 * e1 <= e0` and `4 * e2 <= e1` guarantees `16 * e2 <= e0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mesh Eigenvalue Two-Level Refinement Error Decay) (Python `0/0/0`, `574dd2f36c8139e6`):** exact-Q/integer verification.
