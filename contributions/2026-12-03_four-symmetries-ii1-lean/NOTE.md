# Unitary Commutators & Four Symmetries in Type II_1 Algebras: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal 4-Symmetry Reversed-Product Inversion, 2-Symmetry Conjugation-to-Inverse & Symmetry-Conjugation Closure

- **Original Paper:** Liguang Wang, Zhenquan Wang, Yuanhang Zhang, [arXiv:2612.01119](https://arxiv.org/abs/2612.01119)
- **Date (UTC):** 2026-12-03T15:43:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5de7d1a7e1c73011`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_four_symmetries_ii1.py`](src/verify_four_symmetries_ii1.py), [`lean/FourSymmetriesIi1.lean`](lean/FourSymmetriesIi1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liguang Wang, Zhenquan Wang, and Yuanhang Zhang ([arXiv:2612.01119](https://arxiv.org/abs/2612.01119), *Unitary Commutators and Four Symmetries in Type II_1 Algebras*) prove every unitary in a type II_1 von Neumann algebra is a commutator of two unitaries and a product of four symmetries (answering Bhat--Nayak--Shankar), characterizing limits of two-symmetry products via conjugation-invariant spectral distributions.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal 4-Symmetry Reversed-Product Inversion (`(s1*s2*s3*s4)*(s4*s3*s2*s1) = 1`), 2-Symmetry Conjugation-to-Inverse (`s1*(s1*s2)*s1 = (s1*s2)^-1`) & Unitary Conjugation of Symmetries (`(u*s*u^-1)^2 = 1`) (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core involution algebra in arbitrary associative unital algebras with zero axioms.
2. **Exact-Q `2×2` Rational Householder 4-Symmetry & 2-Symmetry Matrix Audit (Python `0/0/0`):** checks four traceless orthogonal symmetries and exact inversion.
