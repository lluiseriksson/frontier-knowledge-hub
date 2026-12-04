# ChartAlign: Decoder-Free Visual Adaptation for Pictorial Chart Understanding in Large MLLMs: Constructive Lean 4 Universal decoder-free tuning savings proving updating only visual adaptation parameters (`pVis`) while freezing the MLLM decoder (`1 <= pDec`) strictly reduces trainable parameters (`pVis < pVis + pDec`)

- **Original Paper:** Jing Xu, Lutao Yan, Zhihao Shuai, Yiyun Chen, Weikai Yang, [arXiv:2612.03124](https://arxiv.org/abs/2612.03124)
- **Date (UTC):** 2026-12-04T04:51:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e0bb13bf308af3c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chartalign_mllm.py`](src/verify_chartalign_mllm.py), [`lean/ChartalignMllm.lean`](lean/ChartalignMllm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jing Xu, Lutao Yan, Zhihao Shuai, Yiyun Chen, Weikai Yang ([arXiv:2612.03124](https://arxiv.org/abs/2612.03124), *ChartAlign: Decoder-Free Visual Adaptation for Pictorial Chart Understanding in Large MLLMs*) study ChartAlign: Decoder-Free Visual Adaptation for Pictorial Chart Understanding in Large MLLMs.

## Our Verified Contribution

1. **Universal decoder-free tuning savings proving updating only visual adaptation parameters (`pVis`) while freezing the MLLM decoder (`1 <= pDec`) strictly reduces trainable parameters (`pVis < pVis + pDec`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ChartAlign Decoder-Free Visual Adaptation Parameter Footprint Dominance) (Python `0/0/0`, `e0bb13bf308af3c6`):** exact-Q/integer verification.
