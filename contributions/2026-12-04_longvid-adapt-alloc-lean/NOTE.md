# Adaptive Token Allocation for Long Video Understanding: Constructive Lean 4 Universal adaptive-budget conservation proving reallocating `d <= bLo` tokens from low-salience video segments to high-salience keyframes preserves the exact fixed token budget (`(bHi + d) + bMid + (bLo - d) = bHi + bMid + bLo`)

- **Original Paper:** Joseph Huang, Yuning Huang, Fengqing Zhu, [arXiv:2612.00990](https://arxiv.org/abs/2612.00990)
- **Date (UTC):** 2026-12-04T12:05:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6b9b4fc29f83c16`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_longvid_adapt_alloc.py`](src/verify_longvid_adapt_alloc.py), [`lean/LongvidAdaptAlloc.lean`](lean/LongvidAdaptAlloc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joseph Huang, Yuning Huang, Fengqing Zhu ([arXiv:2612.00990](https://arxiv.org/abs/2612.00990), *Adaptive Token Allocation for Long Video Understanding*) study Adaptive Token Allocation for Long Video Understanding.

## Our Verified Contribution

1. **Universal adaptive-budget conservation proving reallocating `d <= bLo` tokens from low-salience video segments to high-salience keyframes preserves the exact fixed token budget (`(bHi + d) + bMid + (bLo - d) = bHi + bMid + bLo`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Long-Video Adaptive Token-Allocation Rebalancing Conservation) (Python `0/0/0`, `f6b9b4fc29f83c16`):** exact-Q/integer verification.
