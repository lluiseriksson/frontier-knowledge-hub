# EgoPVA: When and Where Must We Look? Benchmarking Precise Visual Attention on Egocentric AI Glasses: Constructive Lean 4 Universal Foveated-ROI Attention Pruning proving positive peripheral background pixels `pBg >= 1` under `pRoi + pBg = pFrame` enforce `pRoi < pFrame`

- **Original Paper:** Yuhong Zhang, Ye Tian, Guanhua Chen, Anthony L. Hu, Tiantian Xie, Ci-Jun Gao, Elina Wang, Jie Cui, Yuchen Xu, Lalith Kumar Sree Datta Sasubilli, Ying Choon Wu, Derek F. Wong, Tajana Rosing, Gert Cauwenberghs, Tzyy-Ping Jung, [arXiv:2612.04747](https://arxiv.org/abs/2612.04747)
- **Date (UTC):** 2026-12-04T18:59:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7eebd1198b9d39d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_egopva_vis_att.py`](src/verify_egopva_vis_att.py), [`lean/EgopvaVisAtt.lean`](lean/EgopvaVisAtt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhong Zhang, Ye Tian, Guanhua Chen, Anthony L. Hu, Tiantian Xie, Ci-Jun Gao, Elina Wang, Jie Cui, Yuchen Xu, Lalith Kumar Sree Datta Sasubilli, Ying Choon Wu, Derek F. Wong, Tajana Rosing, Gert Cauwenberghs, Tzyy-Ping Jung ([arXiv:2612.04747](https://arxiv.org/abs/2612.04747), *EgoPVA: When and Where Must We Look? Benchmarking Precise Visual Attention on Egocentric AI Glasses*) study EgoPVA: When and Where Must We Look? Benchmarking Precise Visual Attention on Egocentric AI Glasses.

## Our Verified Contribution

1. **Universal Foveated-ROI Attention Pruning proving positive peripheral background pixels `pBg >= 1` under `pRoi + pBg = pFrame` enforce `pRoi < pFrame` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EgoPVA Egocentric AI-Glasses Foveated-Attention Pixel Bound) (Python `0/0/0`, `7eebd1198b9d39d1`):** exact-Q/integer verification.
