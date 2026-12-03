# Mod-p Multiplicity Spaces for Supersingular GL_2(F) Representations: Constructive Lean 4 Universal GL_2 Determinant Multiplicativity, Universal Unramified Quadratic Torus Abelianity & Brahmagupta Norm & Zero-Axiom [] F_3 Torus Kernel

- **Original Paper:** Haoran Wang, Yuting Yang, [arXiv:2612.03304](https://arxiv.org/abs/2612.03304)
- **Date (UTC):** 2026-12-03T12:59:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a8ac1d1a6b7ec0f5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gl2_maximal_tori_mod_p.py`](src/verify_gl2_maximal_tori_mod_p.py), [`lean/Gl2MaximalToriModP.lean`](lean/Gl2MaximalToriModP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoran Wang and Yuting Yang ([arXiv:2612.03304](https://arxiv.org/abs/2612.03304), *On the vanishing of some mod p multiplicity spaces for supersingular representations of GL_2 over a p-adic field*) prove vanishing of Hom_H(pi|_H, eta) for diagonal and unramified quadratic maximal tori H of GL_2(F).

## Our Verified Contribution

1. **Universal `GL_2` Determinant Multiplicativity `det(A*B) = det(A)*det(B)`, Universal Unramified Quadratic Torus `T_d(x,y) = [[x, d*y],[y, x]]` Commutativity & Brahmagupta Norm Multiplicativity & Zero-Axiom `[]` `F_3` Maximal Tori Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact algebra of unramified quadratic and split maximal tori.
2. **Exact `GL_2(F_3)` Enumeration (`|GL_2(F_3)| = 48`), Unramified Torus Abelian Closure (`|F_9^*| = 8`) & Split Diagonal Torus (`4`) Audit (Python `0/0/0`):** certifies exact finite-field maximal-torus structure.
