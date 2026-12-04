# Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval: Constructive Lean 4 Universal Bit-Quantization Memory Savings proving strict bit-width reduction `bQ < bF` on a non-empty index `1 <= n` yields strictly smaller bit footprint `n * bQ < n * bF` with exact savings `n * (bF - bQ)`

- **Original Paper:** Shu Zhou, Yufei Song, Jinman Leng, Xin Wang, Tao Fan, Hao Wang, [arXiv:2612.05551](https://arxiv.org/abs/2612.05551)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ed672bef7951d28`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bit_scale_retr.py`](src/verify_bit_scale_retr.py), [`lean/BitScaleRetr.lean`](lean/BitScaleRetr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shu Zhou, Yufei Song, Jinman Leng, Xin Wang, Tao Fan, Hao Wang ([arXiv:2612.05551](https://arxiv.org/abs/2612.05551), *Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval*) study Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval.

## Our Verified Contribution

1. **Universal Bit-Quantization Memory Savings proving strict bit-width reduction `bQ < bF` on a non-empty index `1 <= n` yields strictly smaller bit footprint `n * bQ < n * bF` with exact savings `n * (bF - bQ)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bit-Aware Memory-Bounded Dense Retrieval Footprint Law) (Python `0/0/0`, `3ed672bef7951d28`):** exact-Q/integer verification.
