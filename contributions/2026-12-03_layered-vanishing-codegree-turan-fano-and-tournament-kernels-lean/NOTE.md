# Layered Vanishing Hypergraphs & Codegree Turan Density: Constructive Lean 4 Zero-Axiom [] 128-Coloring Fano Obstruction, 64-Tournament K_4^{(3)-}-Freeness & Non-Monochromatic Handshaking

- **Original Paper:** Laihao Ding, Jie Han, Suyun Jiang, Ander Lamaison & Hong Liu, [arXiv:2612.04128](https://arxiv.org/abs/2612.04128)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be1377fe1f9ec867`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_layered_vanishing_codegree_turan.py`](src/verify_layered_vanishing_codegree_turan.py), [`lean/LayeredVanishingCodegreeTuran.lean`](lean/LayeredVanishingCodegreeTuran.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Laihao Ding, Jie Han, Suyun Jiang, Ander Lamaison, and Hong Liu ([arXiv:2612.04128](https://arxiv.org/abs/2612.04128), *Layered vanishing hypergraphs have zero codegree Turan density*) introduce the layered vanishing order for `k`-graphs and prove every layered vanishing `k`-graph satisfies `pi_co(F) = 0`.

## Our Verified Contribution

1. **2 Zero-Axiom `[]` Positive-Codegree Obstruction Kernels (Fano `F_7` & 4-Vertex Tournaments) + Universal Non-Monochromatic Handshaking (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exhaustive 128-coloring kernel certifying the Fano plane `F_7` has ZERO proper 2-colorings (`chi(F_7) >= 3`, forcing `pi_co(F_7) >= 1/2 > 0`); (b) **ZERO-AXIOM `[]`** exhaustive 64-tournament kernel certifying EVERY 4-vertex tournament has `<= 2` directed 3-cycles, so the 3-cycle hypergraph of ANY tournament is automatically `K_4^{(3)-}`-free; and (c) universal balanced non-monochromatic 3-graph codegree floor `m = n/2` and exact handshaking `3*E = 3*m^2*(m - 1)`.
2. **Exact Paley-Tournament `P_7, P_11, P_19, P_23` `(p+1)/4` Codegree & Non-Monochromatic 3-Graph Audit (Python `0/0/0`):** Verifies exact codegree `(p+1)/4 > p/4` on Paley `K_4^{(3)-}`-free 3-graphs, `H_{2m}` handshaking (`m=2..7`), and 3-partite layered-vanishing witnesses.
