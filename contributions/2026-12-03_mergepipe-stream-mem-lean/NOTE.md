# MergePipe: A Budget-Aware Data Management System for Scalable LLM Merging: Constructive Lean 4 Universal peak-memory savings theorem proving layer-streaming merge (`2*M`) uses strictly less RAM than full-expert loading (`K*L*M`) for all `K * L >= 3, M > 0`, saving `(K*L - 2)*M`

- **Original Paper:** Yuanyi Wang, Guanghao Zhu, Yanggan Gu, Su Lu, Yifan Yang, Xijun Xiang, [arXiv:2612.04074](https://arxiv.org/abs/2612.04074)
- **Date (UTC):** 2026-12-04T02:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bef1a307243fd3b1`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_mergepipe_stream_mem.py`](src/verify_mergepipe_stream_mem.py), [`lean/MergepipeStreamMem.lean`](lean/MergepipeStreamMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuanyi Wang, Guanghao Zhu, Yanggan Gu, Su Lu, Yifan Yang, Xijun Xiang ([arXiv:2612.04074](https://arxiv.org/abs/2612.04074), *MergePipe: A Budget-Aware Data Management System for Scalable LLM Merging*) study MergePipe: A Budget-Aware Data Management System for Scalable LLM Merging.

## Our Verified Contribution

1. **Universal peak-memory savings theorem proving layer-streaming merge (`2*M`) uses strictly less RAM than full-expert loading (`K*L*M`) for all `K * L >= 3, M > 0`, saving `(K*L - 2)*M` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MergePipe Streaming Layer-Wise LLM Merging Peak Memory Bound) (Python `0/0/0`, `bef1a307243fd3b1`):** exact-Q/integer verification.
