# Human-centric Content-based Image Retrieval for the Visual Arts: Constructive Lean 4 Universal top-K recall monotonicity proving expanding retrieval cutoff by nonnegative extra matches `e` never decreases cumulative relevant artwork hits (`r <= r + e`) with exact recall gain `(r + e) - r = e`

- **Original Paper:** Nicolas Nadisic, Eva Coudyzer, Aleksandra Pizurica, [arXiv:2612.03723](https://arxiv.org/abs/2612.03723)
- **Date (UTC):** 2026-12-04T04:50:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7e0e6c42f53f183`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_art_cbir_visual_ret.py`](src/verify_art_cbir_visual_ret.py), [`lean/ArtCbirVisualRet.lean`](lean/ArtCbirVisualRet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Nadisic, Eva Coudyzer, Aleksandra Pizurica ([arXiv:2612.03723](https://arxiv.org/abs/2612.03723), *Human-centric Content-based Image Retrieval for the Visual Arts*) study Human-centric Content-based Image Retrieval for the Visual Arts.

## Our Verified Contribution

1. **Universal top-K recall monotonicity proving expanding retrieval cutoff by nonnegative extra matches `e` never decreases cumulative relevant artwork hits (`r <= r + e`) with exact recall gain `(r + e) - r = e` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Human-Centric Visual-Art CBIR Top-K Retrieval Recall Monotonicity) (Python `0/0/0`, `a7e0e6c42f53f183`):** exact-Q/integer verification.
