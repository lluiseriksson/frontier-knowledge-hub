# FastLVU: Fast Long-Video Understanding via Parametric Memory Retrieval: Constructive Lean 4 Universal Long-Video Context Savings proving retrieving `kRet < nLong` keyframes of `d >= 1` visual tokens strictly cuts MLLM sequence length `kRet * d < nLong * d`

- **Original Paper:** Chuiyun Wu, Pengfei Chen, Lingxi Xie, Xinyue Huo, Jiannan Ge, Kaiwen Duan, Jincheng Yang, Jiemin Fang, Xinggang Wang, Wenyu Liu, Qi Tian, [arXiv:2612.06169](https://arxiv.org/abs/2612.06169)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1374389fa6c4472d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fastlvu_pmem.py`](src/verify_fastlvu_pmem.py), [`lean/FastlvuPmem.lean`](lean/FastlvuPmem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chuiyun Wu, Pengfei Chen, Lingxi Xie, Xinyue Huo, Jiannan Ge, Kaiwen Duan, Jincheng Yang, Jiemin Fang, Xinggang Wang, Wenyu Liu, Qi Tian ([arXiv:2612.06169](https://arxiv.org/abs/2612.06169), *FastLVU: Fast Long-Video Understanding via Parametric Memory Retrieval*) study FastLVU: Fast Long-Video Understanding via Parametric Memory Retrieval.

## Our Verified Contribution

1. **Universal Long-Video Context Savings proving retrieving `kRet < nLong` keyframes of `d >= 1` visual tokens strictly cuts MLLM sequence length `kRet * d < nLong * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FastLVU Parametric-Memory Long-Video Token Compression Bound) (Python `0/0/0`, `1374389fa6c4472d`):** exact-Q/integer verification.
