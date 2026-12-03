# Scott Topologies of Spatial Frames: Zero-Axiom Lean 4 Proposition prop:complement-representation Order Isomorphism, Complete Frame Closure & N_5/M_3 Cert

- **Original Paper:** Xiaoquan Xu & Wei Ji, [arXiv:2612.00722](https://arxiv.org/abs/2612.00722)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`84f6fa769acd0d6a`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `3` axiom-free)
- **Files:** [`src/verify_scott_complement_representation.py`](src/verify_scott_complement_representation.py), [`lean/ScottComplementRepresentation.lean`](lean/ScottComplementRepresentation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoquan Xu and Wei Ji ([arXiv:2612.00722](https://arxiv.org/abs/2612.00722), *Scott topologies of spatial frames and co-sobriety of Hoare power spaces*) establish `Proposition prop:complement-representation`: for any complete lattice `P`, complementation `c(C) = P \ C` yields an order isomorphism from the full Smyth power poset `(Q_0(ΩP), ⊇)` of Scott-closed sets onto the spatial frame `(σ(P), ⊆)` of Scott-open sets.

## Our Verified Contribution

1. **Universal `Proposition prop:complement-representation`, Complete Frame Closure & `N_5`/`M_3` Cert (Lean 4):** Over ANY complete lattice `L` on ANY type `P`, proves with **ZERO axioms (`[]`)**: (a) `IsScottOpen L U -> IsScottClosed L (compl U)` and the exact order-reversing isomorphism `(Q_0(ΩP), ⊇) ≅ (σ(P), ⊆)` for double-negation-stable & decidable subsets; (b) complete frame closure of `σ(P)` (`∅`, `P`, binary intersections `U ∩ V` via directedness, and arbitrary unions `⋃_i U_i`); (c) exact constructive `List`-directed equivalence for decidable subsets without `Classical.choice`; PLUS certifies the complete 32-subset complement bijection on `N_5` (`|σ(N_5)| = 8`) and `M_3` (`|σ(M_3)| = 10`) (`[propext]`, `0 Classical.choice`)!
2. **7-Lattice (`C_4, B_2, B_3, M_3, N_5, D_12, C_3 x C_3`) Exact Order-Isomorphism & Frame Audit (Python `0/0/0`):** Exhaustively verifies `79` Scott-closed/Scott-open sets and `1,125` exact order-isomorphism & frame closure checks.
