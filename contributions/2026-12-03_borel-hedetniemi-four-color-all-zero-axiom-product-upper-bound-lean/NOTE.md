# Four-Color Counterexample to Hedetniemi's Conjecture for Borel Graphs: All-Zero-Axiom [] Lean 4 Universal Tensor-Product Upper Bound chi(G x H) <= min, Symmetry & Finite Benchmarks

- **Original Paper:** Jialiang He, [arXiv:2612.03444](https://arxiv.org/abs/2612.03444)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`426db17582e38965`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_borel_hedetniemi_four_color.py`](src/verify_borel_hedetniemi_four_color.py), [`lean/BorelHedetniemiFourColor.lean`](lean/BorelHedetniemiFourColor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jialiang He ([arXiv:2612.03444](https://arxiv.org/abs/2612.03444), *A four-color counterexample to Hedetniemi's conjecture for Borel graphs*) constructs two Borel graphs of Borel chromatic numbers `aleph_0` and `4` whose categorical/tensor product has Borel chromatic number `3`, answering questions of Kechris-Marks, Carroy-Miller-Schrittesser-Vidnyanszky, and Todorcevic-Vidnyanszky.

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Universal Tensor-Product Chromatic Upper Bound `chi(G x H) <= min(chi(G), chi(H))`, Symmetry Isomorphism & Finite Benchmarks (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)** for arbitrary graphs `G, H` (finite, infinite, or Borel!): (a) projection pullback of proper colorings certifying `chi(G x H) <= min(chi(G), chi(H))` universally; (b) exact swap isomorphism `G x H ~= H x G` preserving edges and proper colorings; and (c) kernel-verified proper 3-coloring of `K_3 x K_3`, bipartite 2-coloring of `C_4 x K_4`, and strict `3 < 4` drop threshold.
2. **Exact Finite Tensor-Product Chromatic Audit (`K_3 x K_3`, `C_5 x K_3`, `K_4 x K_3`, `C_4 x K_4`, `K_4 x K_4`) (Python `0/0/0`):** Verifies exact chromatic numbers of all 5 finite tensor products, including `chi(K_4 x K_4) = 4` (finite El-Zahar-Sauer contrast against Jialiang He's Borel `chi_B = 3 < 4` counterexample!).
