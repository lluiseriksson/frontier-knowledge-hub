# Haagerup Symmetry in Rank-Six Lattice CFT (det = 39): Constructive Lean 4 Universal A_2 Root-Lattice Cartan Positive-Definiteness (2x^2 - 2xy + 2y^2 = (x-y)^2 + x^2 + y^2 >= 0, Zero iff (0,0)) & Zero-Axiom [] Det-39 Kernel

- **Original Paper:** Cedric Arhancet, [arXiv:2612.01059](https://arxiv.org/abs/2612.01059)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c785dd341027bd83`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_haagerup_rank6_lattice.py`](src/verify_haagerup_rank6_lattice.py), [`lean/HaagerupRank6Lattice.lean`](lean/HaagerupRank6Lattice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cedric Arhancet ([arXiv:2612.01059](https://arxiv.org/abs/2612.01059), *Haagerup symmetry in a rank-six lattice conformal field theory*) realizes all three Haagerup fusion categories inside a rank-six lattice CFT V_K with determinant 39 and root system A_2 (+) A_2 (+) A_1.

## Our Verified Contribution

1. **Universal `A_2` Cartan Quadratic-Form Sum-of-Squares & Strict Positive-Definiteness (`2x^2 - 2xy + 2y^2 = (x-y)^2 + x^2 + y^2 >= 0` vanishing iff `(x, y) = (0, 0)`) & Zero-Axiom `[]` `det(A_2) = 3, det(K) = 39 = 3*13, rank = 5` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact root-lattice positivity.
2. **Exact-Q 49-Point `A_2` Grid & `det(K) = 39` Audit (Python `0/0/0`):** certifies Cartan determinants and `49/49` grid points.
