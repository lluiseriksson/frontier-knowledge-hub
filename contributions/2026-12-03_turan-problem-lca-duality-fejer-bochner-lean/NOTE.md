# Duality for the Turan Problem on LCA Groups: Constructive Lean 4 Universal Z_4 Bochner Duality Bound, Toeplitz PSD Sum-of-Squares & Zero-Axiom [] Fejer Kernel

- **Original Paper:** Frederik Broucke & Szilard Gy. Revesz, [arXiv:2612.03944](https://arxiv.org/abs/2612.03944)
- **Date (UTC):** 2026-12-03T09:22:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cb877e23f4bab7c8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_turan_problem_lca_duality.py`](src/verify_turan_problem_lca_duality.py), [`lean/TuranProblemLCADuality.lean`](lean/TuranProblemLCADuality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Frederik Broucke and Szilard Gy. Revesz ([arXiv:2612.03944](https://arxiv.org/abs/2612.03944), *Duality for the Turan problem on locally compact Abelian groups*) establish a duality framework in symmetrized Wiener amalgam spaces for maximizing the Haar integral of normalized positive-definite functions supported on a symmetric neighborhood `Omega`.

## Our Verified Contribution

1. **Universal `Z_4` Bochner Duality Bound `sum f <= 2` (Sharp at Fejer), Universal Toeplitz Sum-of-Squares PSD Decomposition & Zero-Axiom `[]` Fejer `Z_4/Z_8` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that Bochner nonnegativity `D - 2a >= 0` forces `sum f <= 2*D` with equality at `2a = D`, proves the exact 4-square Toeplitz decomposition `v^T T_f v = sum (v_i + v_{i+1})^2 >= 0`, and certifies Fejer primal=dual optimality with zero axioms.
2. **4-Group (`Z_8, Z_{12}, Z_{15}, Z_{20}`) Poisson-Subgroup Primal=Dual & 81-Vector Toeplitz PSD Audit (Python `0/0/0`):** verifies exact equality `sum f = m` via Dirac-comb subgroup certificates.
