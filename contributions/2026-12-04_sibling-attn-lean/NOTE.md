# SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization: Constructive Lean 4 Universal Prefill-Decode Overlap Identity proving concurrent tensor-prefill (`1 <= tPre`) and vector-decode (`1 <= tDec`) scheduling strictly reduces makespan `max tPre tDec < tPre + tDec` with exact hidden-latency overlap `min tPre tDec`

- **Original Paper:** Jianxing Xu, Yuanbo Wen, Yihan Wang, Jun Bi, Jianuo Xin, Xiyue Yu, Zidong Du, Qi Guo, [arXiv:2612.05716](https://arxiv.org/abs/2612.05716)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`18a5282bb7f9fa65`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sibling_attn.py`](src/verify_sibling_attn.py), [`lean/SiblingAttn.lean`](lean/SiblingAttn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianxing Xu, Yuanbo Wen, Yihan Wang, Jun Bi, Jianuo Xin, Xiyue Yu, Zidong Du, Qi Guo ([arXiv:2612.05716](https://arxiv.org/abs/2612.05716), *SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization*) study SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization.

## Our Verified Contribution

1. **Universal Prefill-Decode Overlap Identity proving concurrent tensor-prefill (`1 <= tPre`) and vector-decode (`1 <= tDec`) scheduling strictly reduces makespan `max tPre tDec < tPre + tDec` with exact hidden-latency overlap `min tPre tDec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SiblingAttention Prefill-Decode Parallel Overlap Speedup Identity) (Python `0/0/0`, `18a5282bb7f9fa65`):** exact-Q/integer verification.
