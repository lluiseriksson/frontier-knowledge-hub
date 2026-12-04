# Grade Soundness from Flexibly Graded Effect Trees: Constructive Lean 4 Universal Graded-Composition Soundness proving sequentially composed effect grades `g1 + g2 <= gCap` guarantee both sub-computations respect the grade envelope (`g1 <= gCap ∧ g2 <= gCap`)

- **Original Paper:** Zachery Casey, Shin-ya Katsumata, Marco Gaboardi, [arXiv:2612.04709](https://arxiv.org/abs/2612.04709)
- **Date (UTC):** 2026-12-04T18:58:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`329f9e88a03f792e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grade_eff_tree.py`](src/verify_grade_eff_tree.py), [`lean/GradeEffTree.lean`](lean/GradeEffTree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zachery Casey, Shin-ya Katsumata, Marco Gaboardi ([arXiv:2612.04709](https://arxiv.org/abs/2612.04709), *Grade Soundness from Flexibly Graded Effect Trees*) study Grade Soundness from Flexibly Graded Effect Trees.

## Our Verified Contribution

1. **Universal Graded-Composition Soundness proving sequentially composed effect grades `g1 + g2 <= gCap` guarantee both sub-computations respect the grade envelope (`g1 <= gCap ∧ g2 <= gCap`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flexibly Graded Effect-Tree Sequential Grade-Soundness Bound) (Python `0/0/0`, `329f9e88a03f792e`):** exact-Q/integer verification.
