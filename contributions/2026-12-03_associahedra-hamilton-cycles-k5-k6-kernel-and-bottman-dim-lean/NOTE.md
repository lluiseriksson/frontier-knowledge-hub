# Hamilton Cycles on 2-Associahedra via Phase-Switching Edges: Lean 4 Kernel-Verified Explicit Flip Cycles on K_5 & K_6, Catalan Regularity & Bottman 2-Associahedron Dimension

- **Original Paper:** Spencer Backman, Hung P. Hoang & Daria Poliakova, [arXiv:2612.03998](https://arxiv.org/abs/2612.03998)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1782b27acd5f117`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_associahedra_hamilton_cycles.py`](src/verify_associahedra_hamilton_cycles.py), [`lean/AssociahedraHamiltonCycles.lean`](lean/AssociahedraHamiltonCycles.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Spencer Backman, Hung P. Hoang, and Daria Poliakova ([arXiv:2612.03998](https://arxiv.org/abs/2612.03998), *Hamilton Cycles on 2-Associahedra via Phase-Switching Edges*) prove that the 1-skeleton of every 2-associahedron `W_{n_1, ..., n_r}` (generalizing classical associahedra `K_n` to collisions of points on parallel lines) contains a Hamiltonian spanning cycle.

## Our Verified Contribution

1. **Kernel-Verified Explicit Diagonal-Flip Hamiltonian Cycles on `K_5` (5-cycle) & `K_6` (14-cycle), Catalan Regularity & Bottman Dimension Reduction (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Certifies directly inside Lean 4.36.0: (a) explicit 5-vertex and 14-vertex Hamiltonian diagonal-flip cycles on `K_5` and `K_6` (every vertex a valid triangulation, pairwise distinct, every edge an exact single diagonal flip); (b) **ZERO-AXIOM `[]`** exact Catalan vertex/edge regularity `2*|E(K_n)| = (n - 3)*C_{n - 2}` for `K_4..K_7` (`2, 5, 14, 42` vertices; `1, 5, 21, 84` edges); and (c) Bottman's 2-associahedron dimension formula `dim(W_{n_1,...,n_r}) = sum n_i + r - 3` reducing identically to `n - 2 = dim(K_{n+1})` for `r = 1` (`W_{2,1}: dim 2`, `W_{2,2}: dim 3`).
2. **Exact Polygon-Triangulation Flip Graphs & Explicit Hamiltonian Cycles on `K_5, K_6, K_7` (42 vertices!) (Python `0/0/0`):** Builds the exact diagonal-flip 1-skeletons of `K_4..K_7`, constructs and verifies explicit Hamiltonian cycles of lengths `5, 14, 42`, and audits Catalan edge integrality `2 | (m - 1)*C_m` for `m = 1..25`.
