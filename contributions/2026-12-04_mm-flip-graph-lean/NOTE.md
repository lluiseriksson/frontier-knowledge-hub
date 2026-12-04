# Formalizing the Connectivity Theorem for the Matrix Multiplication Flip Graph in ACL2: Constructive Lean 4 Universal Flip-Graph Reduction Monotonicity proving applying `k >= 1` rank-1 reductions (`k <= r0`) along a connected flip-graph path strictly lowers bilinear tensor rank `r0 - k < r0` while preserving exact step accounting `(r0 - k) + k = r0`

- **Original Paper:** Quan Luu (Northeastern University), Zeke Medley (Northeastern University), Panagiotis Manolios (Northeastern University), [arXiv:2612.05729](https://arxiv.org/abs/2612.05729)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7414d748920d3c42`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mm_flip_graph.py`](src/verify_mm_flip_graph.py), [`lean/MmFlipGraph.lean`](lean/MmFlipGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Quan Luu (Northeastern University), Zeke Medley (Northeastern University), Panagiotis Manolios (Northeastern University) ([arXiv:2612.05729](https://arxiv.org/abs/2612.05729), *Formalizing the Connectivity Theorem for the Matrix Multiplication Flip Graph in ACL2*) study Formalizing the Connectivity Theorem for the Matrix Multiplication Flip Graph in ACL2.

## Our Verified Contribution

1. **Universal Flip-Graph Reduction Monotonicity proving applying `k >= 1` rank-1 reductions (`k <= r0`) along a connected flip-graph path strictly lowers bilinear tensor rank `r0 - k < r0` while preserving exact step accounting `(r0 - k) + k = r0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Matrix-Multiplication Flip-Graph Bilinear Rank-Reduction Conservation) (Python `0/0/0`, `7414d748920d3c42`):** exact-Q/integer verification.
