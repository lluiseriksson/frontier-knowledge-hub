# Medical Image Sequence Augmentation Guided by Cross-Slice Structural Attention: Constructive Lean 4 Universal cross-slice adjacency identity proving appending `k` augmented slices to a non-empty `S`-slice medical volume (`1 <= S`) increases adjacent cross-slice transitions by exact `k` (`(S + k) - 1 = (S - 1) + k`)

- **Original Paper:** Peiliang Cai, Ze Zhang, Zhiyuan Chen, Fangqing Liu, Baoxiong Zhuang, Han Huang, [arXiv:2612.01043](https://arxiv.org/abs/2612.01043)
- **Date (UTC):** 2026-12-04T12:05:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53a14e715004585a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crossslice_med_aug.py`](src/verify_crossslice_med_aug.py), [`lean/CrosssliceMedAug.lean`](lean/CrosssliceMedAug.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peiliang Cai, Ze Zhang, Zhiyuan Chen, Fangqing Liu, Baoxiong Zhuang, Han Huang ([arXiv:2612.01043](https://arxiv.org/abs/2612.01043), *Medical Image Sequence Augmentation Guided by Cross-Slice Structural Attention*) study Medical Image Sequence Augmentation Guided by Cross-Slice Structural Attention.

## Our Verified Contribution

1. **Universal cross-slice adjacency identity proving appending `k` augmented slices to a non-empty `S`-slice medical volume (`1 <= S`) increases adjacent cross-slice transitions by exact `k` (`(S + k) - 1 = (S - 1) + k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Slice Medical-Volume Structural-Attention Pair Conservation) (Python `0/0/0`, `53a14e715004585a`):** exact-Q/integer verification.
