# Extremal Geometry of Narain Lattices: Constructive Lean 4 Lorentzian T-Duality & Double Zero-Axiom [] D_5..E_8 Optimal Scalar Gaps (1, 4/3, 3/2, 2) + Charge-9 Bound Kernel

- **Original Paper:** Avi Mehra, [arXiv:2612.03720](https://arxiv.org/abs/2612.03720)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a7fcffc5e7e839e`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_extremal_narain_lattices.py`](src/verify_extremal_narain_lattices.py), [`lean/ExtremalNarainLattices.lean`](lean/ExtremalNarainLattices.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Avi Mehra ([arXiv:2612.03720](https://arxiv.org/abs/2612.03720), *Extremal Geometry of Narain Lattices*) proves `2*Delta_sc <= (gamma'_c)^2` via the Berge-Martinet constant, identifies the unique optimal charge 5..8 Narain lattices (`D_5, E_6, E_7, E_8` gluings with scalar gaps `1, 4/3, 3/2, 2`), and establishes `gamma'_9 <= 46/25`.

## Our Verified Contribution

1. **Universal Lorentzian T-Duality Invariance & Double Zero-Axiom `[]` `D_5/E_6/E_7/E_8` Optimal Gap + `gamma'_9 <= 46/25` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves `p_L^2 - p_R^2 = (p_L - p_R)(p_L + p_R)` and T-duality invariance, certifies the exact scalar-gap hierarchy `1 < 4/3 < 3/2 < 2` and `(46/25)^2 = 2116/625 < 4` with zero axioms, and kernel-verifies the exact inverse Cartan columns of `D_5` (`min(D_5*)=1`) and `E_6` (`min(E_6*)=4/3`).
2. **Exact Cartan Inverse Gram Matrices & Dual Minimal Norms for `D_5, E_6, E_7, E_8` Audit (Python `0/0/0`):** computes exact rational `G^{-1}` and determinants `(4, 3, 2, 1)` certifying `min(L*) = (1, 4/3, 3/2, 2)` and `(gamma'_9)^2 <= 2116/625`.
