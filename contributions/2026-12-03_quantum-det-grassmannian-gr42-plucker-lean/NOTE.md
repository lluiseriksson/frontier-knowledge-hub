# Quantum Determinant & Quantum Grassmannian O_q(Gr(4,2)): Constructive Lean 4 Universal Klein-Quadric Plucker Identity, Gaussian q-Binomial Poincare Factorization & Zero-Axiom [] Weyl Kernel

- **Original Paper:** Arnab Bhattacharjee, Petr Somberg, [arXiv:2612.04165](https://arxiv.org/abs/2612.04165)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eeb19713cd8b3f64`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_det_grassmannian_gr42.py`](src/verify_quantum_det_grassmannian_gr42.py), [`lean/QuantumDetGrassmannianGr42.lean`](lean/QuantumDetGrassmannianGr42.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arnab Bhattacharjee and Petr Somberg ([arXiv:2612.04165](https://arxiv.org/abs/2612.04165), *Quantum determinant, generalized Verma modules and the Grassmanian O_q(Gr(4,2))*) study quantum determinants, generalized Verma modules, and algebraic relations of the quantum Grassmannian `O_q(Gr(4, 2))`.

## Our Verified Contribution

1. **Universal `Gr(4, 2)` Klein-Quadric Plucker Identity `p_{12} p_{34} - p_{13} p_{24} + p_{14} p_{23} = 0`, Universal Gaussian `q`-Binomial `[4 choose 2]_q = (1+q^2)(1+q+q^2)` Factorization & Zero-Axiom `[]` `dim=6`/Weyl Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact Klein quadric relation for arbitrary 2x4 matrices and the palindromic `q`-Poincare factorization.
2. **5-Matrix `Gr(4, 2)` Plucker, Rational Gaussian `q`-Binomial & Weyl `q = -1` Clock-Shift Audit (Python `0/0/0`):** certifies exact `q`-binomial identity across 5 rational values of `q`.
