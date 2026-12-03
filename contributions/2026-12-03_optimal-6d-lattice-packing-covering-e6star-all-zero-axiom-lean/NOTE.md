# Optimal 6D Lattice Packing-Covering Ratio: ALL-3 ZERO-AXIOM [] Lean 4 Exact Radical Bracket 16*798 < 113^2, E_6^* Min-Norm 4/3 & Hermite/Covering-Radius Walls

- **Original Paper:** Sven Ahrend & Achill Schurmann, [arXiv:2612.04192](https://arxiv.org/abs/2612.04192)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e08f6cdf6395f59`), Lean 4.36.0 `3/3` (**ALL `3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_optimal_6d_packing_covering.py`](src/verify_optimal_6d_packing_covering.py), [`lean/Optimal6DPackingCovering.lean`](lean/Optimal6DPackingCovering.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sven Ahrend and Achill Schurmann ([arXiv:2612.04192](https://arxiv.org/abs/2612.04192), *The optimal lattice packing-covering in dimension six*) prove that the Schurmann-Vallentin lattice `L_6^{pc}` is, up to similarity, the unique 6-dimensional lattice minimizing the packing-covering ratio `gamma_pc(L) = 2 * sqrt(2*sqrt(798) - 56) = 1.41108...`, via rational linear inequalities refining `E_6^*`.

## Our Verified Contribution

1. **ALL-3 ZERO-AXIOM `[]` Exact Radical Bracket `16*798 = 12768 < 12769 = 113^2`, `E_6^*` Minimal-Norm `4/3` & `Z^6` Comparison Wall (Lean 4 `3/3`, ALL `3` axiom-free `[]`, `0 Classical.choice`):** Proves with ZERO axioms (`[]` on every theorem!): (a) exact integer clearing of the Schurmann-Vallentin optimal ratio `gamma_pc(L_6^{pc}) = 2*sqrt(2*sqrt(798)-56) < sqrt(2)` via `16*798 = 12768 < 12769 = 113^2` (beating `1.41109` and `Z^6`'s `sqrt(6)`); (b) exact `E_6^*` Gram determinant `det(G_{E_6^*}) = 1/3`, minimal norm `4/3`, and Hermite constant `gamma(E_6^*)^2 = 2`; and (c) exact `A_d^*` and `Z^d` packing-covering ratio hierarchy certifying `L_6^{pc}` strictly beats `E_6^*`, `A_6^*`, and `Z^6`.
2. **Exact `E_6`/`E_6^*` Gram-Matrix Inversion, Shortest-Vector Enumeration & Rational Radical Audit (Python `0/0/0`):** Constructs the exact `6x6` `E_6` Cartan matrix (`det = 3`), inverts it over `Q` to obtain `E_6^*` (`det = 1/3`, min norm `4/3`), verifies all 54 shortest vectors of `E_6^*`, and brackets `2*sqrt(2*sqrt(798)-56)` to 12 exact decimal digits.
