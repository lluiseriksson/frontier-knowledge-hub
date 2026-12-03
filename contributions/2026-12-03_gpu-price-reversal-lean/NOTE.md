# When GPU Price Measures Disagree: A Multi-Source Analysis of Benchmark Sensitivity: Constructive Lean 4 Universal Constructive Price-Index Sign-Reversal Existence Theorem (Falling Mean vs Rising Weighted Index)

- **Original Paper:** Jooya Wong, Genliang Liu, Huaizhi Cao, [arXiv:2612.00970](https://arxiv.org/abs/2612.00970)
- **Date (UTC):** 2026-12-03T17:03:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c623ff92a92246b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gpu_price_reversal.py`](src/verify_gpu_price_reversal.py), [`lean/GpuPriceReversal.lean`](lean/GpuPriceReversal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jooya Wong, Genliang Liu, Huaizhi Cao ([arXiv:2612.00970](https://arxiv.org/abs/2612.00970), *When GPU Price Measures Disagree: A Multi-Source Analysis of Benchmark Sensitivity*) show identical multi-source GPU rental quotes produce opposite price-trend directions depending on index weighting and aggregation.

## Our Verified Contribution

1. **Universal Constructive Price-Index Sign-Reversal Existence Theorem (Falling Mean vs Rising Weighted Index) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Multi-Tier Mean/Median/Weighted Index Reversal Audit (Python `0/0/0`, `2c623ff92a92246b`):** exact-Q/integer verification.
