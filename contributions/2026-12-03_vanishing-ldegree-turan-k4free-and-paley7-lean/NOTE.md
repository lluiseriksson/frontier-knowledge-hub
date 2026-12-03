# Vanishing l-Degree Turan Densities: Constructive Lean 4 Pigeonhole Non-3-Partiteness of K_4^(3), Turan 5/9 Edge Law & Zero-Axiom [] Turan(9)/Paley(7) K_4-Free Kernel

- **Original Paper:** Hao Lin & Wenling Zhou, [arXiv:2612.03830](https://arxiv.org/abs/2612.03830)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d69f9881316a5941`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_vanishing_ldegree_turan.py`](src/verify_vanishing_ldegree_turan.py), [`lean/VanishingLDegreeTuran.lean`](lean/VanishingLDegreeTuran.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Lin and Wenling Zhou ([arXiv:2612.03830](https://arxiv.org/abs/2612.03830), *Vanishing `l`-degree Turan densities: characterization and complexity*) characterize all `k`-uniform hypergraphs with vanishing `l`-degree Turan density `pi_l(F) = 0`, extending Erdos's `l = 1` `k`-partite characterization to `l >= 2`.

## Our Verified Contribution

1. **Universal Pigeonhole Non-3-Partiteness of `K_4^{(3)}`, Universal Turan `5/9` Edge-Count Identity & Zero-Axiom `[]` `Turan(9)` + `Paley(7)` `K_4^{(3)}`-Free Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves no 3-coloring injects `Fin 4 -> Fin 3`, proves `2*m^3 + 3*m*(m-1)*m = 5*m^3 - 3*m^2`, and exhaustively kernel-verifies `K_4^{(3)}`-freeness of Turan's 54-edge 3-part graph on `n=9` and the Paley `P_7` cyclic 3-graph.
2. **Exhaustive 3-Partiteness (`F_5` vs `P_4^{(3)}`), Turan `> 5/9` Density & Paley `P_7` Uniform-Codegree Audit (Python `0/0/0`):** separates non-3-partite `F_5` (`pi_1 > 0, pi_2 = 0`) from 3-partite `P_4^{(3)}` (`pi_1 = pi_2 = 0`), verifies `|E|/C(3m,3) > 5/9` for all `m=2..14`, and confirms uniform codegree `2` in `K_4^{(3)}`-free Paley `P_7`.
