# Arbitrarily High Homology of Graph Persistence Fibers: Constructive Lean 4 Kunneth Mobius-Product Betti Sum (= 2^r), Vanishing Euler Characteristic & 3r-Vertex Graph Bounds

- **Original Paper:** Santiago Pineda Montoya, Edisson Gallego Gonzalez, Jaiberth Porras Barrera & Johan Heriberto Rua Munoz, [arXiv:2612.02806](https://arxiv.org/abs/2612.02806)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc8417cd43ab120b`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_graph_persistence_fibers_homology.py`](src/verify_graph_persistence_fibers_homology.py), [`lean/GraphPersistenceFibersHomology.lean`](lean/GraphPersistenceFibersHomology.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santiago Pineda Montoya, Edisson Gallego Gonzalez, Jaiberth Porras Barrera, and Johan Heriberto Rua Munoz ([arXiv:2612.02806](https://arxiv.org/abs/2612.02806), *Persistence fibers of connected graphs can have arbitrarily high homology*) refute the Leygonie-Henselman-Petrusek conjecture by constructing, for every `r >= 1`, a connected planar graph on `3r` vertices (`Delta <= 3`) whose persistence fiber is homeomorphic to the product of `r` closed Mobius bands `M^r ~= T^r`.

## Our Verified Contribution

1. **Kunneth `M^r ~= T^r` Total Betti Sum (`2^r`), Vanishing Euler Characteristic, Higher-Homology Refutation & `3r`-Vertex Bounds (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for EVERY `r`: (a) total Kunneth Betti number `sum_{k=0}^r C(r, k) = 2^r`; (b) exact vanishing Euler characteristic `chi(M^{r+1}) = sum_{k=0}^{r+1} (-1)^k C(r+1, k) = 0`; (c) **unconditional arbitrarily high homology** for EVERY `r >= 2`: `beta_r(M^r) = 1 > 0` AND `r + 1 < 2^r` (strictly positive total homology above degree 1: `2^r - r - 1 > 0`!); and (d) exact handshaking & cycle-rank envelope `6r - 2 <= 2|E| <= 9r` and `2*b_1(G) <= 3r + 2` for every connected `3r`-vertex graph with `Delta <= 3`.
2. **Exact Kunneth Convolution & Explicit Planar `3r`-Vertex Graph Audit (Python `0/0/0`):** Verifies iterated Kunneth Poincare polynomials `(1 + t)^r` for `r = 1..15` plus explicit connected planar triangle-chain graphs `G_r` (`|V| = 3r`, `|E| = 4r - 1`, `Delta <= 3`, `b_1 = r`) for `r = 1..12`.
