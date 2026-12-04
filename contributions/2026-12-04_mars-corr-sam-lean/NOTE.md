# MARS: Segment Anything via Correspondence Matching: Constructive Lean 4 Universal dense-correspondence partition proving matched and unmatched foreground-background pixels (`nMatch + nUnmatch = nPix`) bound matched count (`nMatch <= nPix`) and uniquely fix `nUnmatch = nPix - nMatch`

- **Original Paper:** Yufei Deng, Youmin Zhang, Junchao Yuan, Chenyang Fu, Yuchen Wan, Rong Xiao, [arXiv:2612.02457](https://arxiv.org/abs/2612.02457)
- **Date (UTC):** 2026-12-04T09:44:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05b706304d52152c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mars_corr_sam.py`](src/verify_mars_corr_sam.py), [`lean/MarsCorrSam.lean`](lean/MarsCorrSam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yufei Deng, Youmin Zhang, Junchao Yuan, Chenyang Fu, Yuchen Wan, Rong Xiao ([arXiv:2612.02457](https://arxiv.org/abs/2612.02457), *MARS: Segment Anything via Correspondence Matching*) study MARS: Segment Anything via Correspondence Matching.

## Our Verified Contribution

1. **Universal dense-correspondence partition proving matched and unmatched foreground-background pixels (`nMatch + nUnmatch = nPix`) bound matched count (`nMatch <= nPix`) and uniquely fix `nUnmatch = nPix - nMatch` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MARS Correspondence-Matching Segmentation Pixel-Partition Conservation) (Python `0/0/0`, `05b706304d52152c`):** exact-Q/integer verification.
