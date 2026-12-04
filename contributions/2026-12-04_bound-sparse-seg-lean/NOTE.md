# Boundary Adaptation for Sparse Segmentation Refinement: Constructive Lean 4 Universal Sparse Boundary-Pixel Dominance proving nonempty interior pixels `nInt >= 1` under `nBnd + nInt = nPix` guarantees `nBnd < nPix`

- **Original Paper:** Kent Gauen, Sara Fridovich-Keil, [arXiv:2612.00311](https://arxiv.org/abs/2612.00311)
- **Date (UTC):** 2026-12-04T12:06:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10afab9164b93e8d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bound_sparse_seg.py`](src/verify_bound_sparse_seg.py), [`lean/BoundSparseSeg.lean`](lean/BoundSparseSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kent Gauen, Sara Fridovich-Keil ([arXiv:2612.00311](https://arxiv.org/abs/2612.00311), *Boundary Adaptation for Sparse Segmentation Refinement*) study Boundary Adaptation for Sparse Segmentation Refinement.

## Our Verified Contribution

1. **Universal Sparse Boundary-Pixel Dominance proving nonempty interior pixels `nInt >= 1` under `nBnd + nInt = nPix` guarantees `nBnd < nPix` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse Segmentation Boundary-Refinement Pixel Bound) (Python `0/0/0`, `10afab9164b93e8d`):** exact-Q/integer verification.
