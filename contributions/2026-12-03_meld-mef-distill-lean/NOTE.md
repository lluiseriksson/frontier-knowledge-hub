# MELD: Efficient Semantic-Aware Multi-Exposure Fusion via Large-Model Distillation: Constructive Lean 4 Universal exposure-bracket span theorem proving fusing two exposures `e1, e2` covers the full dynamic range `[min e1 e2, max e1 e2]` with nonnegative span `min e1 e2 <= max e1 e2` and `min e1 e2 + max e1 e2 = e1 + e2`

- **Original Paper:** Jianfeng Ding, Linfeng Tang, Hao Zhang, Xunpeng Yi, Muhang Cheng, Huabing Zhou, [arXiv:2612.03783](https://arxiv.org/abs/2612.03783)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad9cfc1655f96135`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meld_mef_distill.py`](src/verify_meld_mef_distill.py), [`lean/MeldMefDistill.lean`](lean/MeldMefDistill.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianfeng Ding, Linfeng Tang, Hao Zhang, Xunpeng Yi, Muhang Cheng, Huabing Zhou ([arXiv:2612.03783](https://arxiv.org/abs/2612.03783), *MELD: Efficient Semantic-Aware Multi-Exposure Fusion via Large-Model Distillation*) study MELD: Efficient Semantic-Aware Multi-Exposure Fusion via Large-Model Distillation.

## Our Verified Contribution

1. **Universal exposure-bracket span theorem proving fusing two exposures `e1, e2` covers the full dynamic range `[min e1 e2, max e1 e2]` with nonnegative span `min e1 e2 <= max e1 e2` and `min e1 e2 + max e1 e2 = e1 + e2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MELD Multi-Exposure Fusion Dynamic-Range Bracket Span Bound) (Python `0/0/0`, `ad9cfc1655f96135`):** exact-Q/integer verification.
