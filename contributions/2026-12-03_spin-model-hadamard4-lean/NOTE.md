# Intersections of Spin Model Subfactors & Order-4 Hadamard Matrices: Constructive Lean 4 Universal Walsh--Hadamard H_4 Parseval Energy ||H_4 x||^2 = 4||x||^2, Universal Deformed Order-4 Complex Hadamard Row-Norm Invariance & Zero-Axiom [] H_4 Kernel

- **Original Paper:** Keshab Chandra Bakshi, Indrajit Ghosh, Sumit Kumar, [arXiv:2612.03888](https://arxiv.org/abs/2612.03888)
- **Date (UTC):** 2026-12-03T14:18:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4c1dad87687eec0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spin_model_hadamard4.py`](src/verify_spin_model_hadamard4.py), [`lean/SpinModelHadamard4.lean`](lean/SpinModelHadamard4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keshab Chandra Bakshi, Indrajit Ghosh, and Sumit Kumar ([arXiv:2612.03888](https://arxiv.org/abs/2612.03888), *Intersections of Spin Model Subfactors and Random Walks*) analyze intersections of spin model subfactors built from the canonical one-parameter family of complex Hadamard matrices of order 4.

## Our Verified Contribution

1. **Universal Walsh--Hadamard `H_4` Parseval Energy Conservation `||H_4 x||^2 = 4 * ||x||^2` over `Int^4`, Universal One-Parameter Deformed Order-4 Hadamard Row-Norm Invariance (`c^2 + s^2 = D^2 -> row norm^2 = 4*D^2`) & Zero-Axiom `[]` `H_4 * H_4^T = 4*I` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively order-4 Hadamard unitarity and deformation norm invariance.
2. **Complete 16-Entry `H_4^T H_4 = 4*I` Orthogonality & Rational Phase Periodicity Audit (Python `0/0/0`):** certifies exact order-4 Hadamard subfactor structure.
