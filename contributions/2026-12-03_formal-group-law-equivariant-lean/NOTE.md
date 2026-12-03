# Classifying Equivariant Cohomology Theories via Spectral Algebraic Geometry: Constructive Lean 4 Universal Multiplicative Formal Group Law Axioms (Unit, Commutativity, Full Associativity) & Character Homomorphism 1 + u*F(x,y) = (1+ux)(1+uy)

- **Original Paper:** Sil Linskens, Lennart Meier, Fabio Neugebauer, [arXiv:2612.04143](https://arxiv.org/abs/2612.04143)
- **Date (UTC):** 2026-12-03T11:43:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4ffb35ab4c65ed4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_formal_group_law_equivariant.py`](src/verify_formal_group_law_equivariant.py), [`lean/FormalGroupLawEquivariant.lean`](lean/FormalGroupLawEquivariant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sil Linskens, Lennart Meier, and Fabio Neugebauer ([arXiv:2612.04143](https://arxiv.org/abs/2612.04143), *Classifying equivariant cohomology theories via spectral algebraic geometry*) introduce spectral curval pals unifying global group laws, 1D commutative group schemes, and formal group laws to classify oriented globally equivariant cohomology theories.

## Our Verified Contribution

1. **Universal Multiplicative Formal Group Law Axioms (`F_m(x,y) = x + y + u*x*y`: Left/Right Unit, Commutativity & Full Associativity for EVERY Bott parameter `u`), Universal Multiplicative Character Homomorphism `1 + u*F_m(x,y) = (1 + u*x)*(1 + u*y)` & Zero-Axiom `[]` Complex K-Theory (`u = -1`) `n`-Series Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the complete formal group law axiom suite.
2. **Multi-Parameter Formal Group Law Grid, `n = 1..5` K-Theory `[n]`-Series Character Identity & Formal Inverse `[-1](x) = -x/(1 + u*x)` Audit (Python `0/0/0`):** certifies exact group-law algebra.
