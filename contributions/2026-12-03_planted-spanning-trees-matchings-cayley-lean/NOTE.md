# Recovery of Planted Spanning Trees & Perfect Matchings via Noisy MLE: Constructive Lean 4 Universal Symmetric-Difference Parity + TWO Zero-Axiom [] Edge-Density & Cayley/Double-Factorial Kernels

- **Original Paper:** Zongchen Chen, Souvik Dhara, Aditya Lonkar, [arXiv:2612.03335](https://arxiv.org/abs/2612.03335)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`625a09bcf5ff3006`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_planted_spanning_trees_matchings.py`](src/verify_planted_spanning_trees_matchings.py), [`lean/PlantedSpanningTreesMatchings.lean`](lean/PlantedSpanningTreesMatchings.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zongchen Chen, Souvik Dhara, and Aditya Lonkar ([arXiv:2612.03335](https://arxiv.org/abs/2612.03335), *Improved Recovery of Planted Spanning Trees and Perfect Matchings via Noisy Maximum Likelihood*) improve recovery thresholds for planted spanning trees and perfect matchings under noisy edge observations.

## Our Verified Contribution

1. **Universal Equal-Size Symmetric-Difference Even-Parity Law + TWO Zero-Axiom `[]` Spanning-Tree Edge-Density (`2/n`) & Cayley/Double-Factorial Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively `|E1 Delta E2| = 2*(m - k)` for equal-size trees/matchings and certifies `n^{n-2}` (`n=2..6`) and `(2m-1)!!` (`m=1..4`) with zero axioms.
2. **Exact Kirchhoff Matrix-Tree Cofactor `det(L_0(K_n)) = n^{n-2}` (`n=2..7`) & Exhaustive `K_2..K_8` Perfect-Matching Enumeration Audit (Python `0/0/0`):** certifies exact Cayley counts `(1,3,16,125,1296,16807)` and `(1,3,15,105)`.
