# AOG-Net: Adaptive Ocean Graph Learning and Bidirectional Mamba Network for Sea Surface Temperature Forecasting: Constructive Lean 4 Universal bidirectional-SSM complexity separation proving linear bidirectional scan cost `2 * L` is strictly smaller than quadratic self-attention `L^2` for all sequence lengths `L >= 3`

- **Original Paper:** Xiaowei Zhou, Junxiang Hu, Yanwei Yu, Feng Gao, Yanguo Jing, Junyu Dong, [arXiv:2612.02988](https://arxiv.org/abs/2612.02988)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81f8912723d0a865`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aognet_bimamba_lin.py`](src/verify_aognet_bimamba_lin.py), [`lean/AognetBimambaLin.lean`](lean/AognetBimambaLin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaowei Zhou, Junxiang Hu, Yanwei Yu, Feng Gao, Yanguo Jing, Junyu Dong ([arXiv:2612.02988](https://arxiv.org/abs/2612.02988), *AOG-Net: Adaptive Ocean Graph Learning and Bidirectional Mamba Network for Sea Surface Temperature Forecasting*) study AOG-Net: Adaptive Ocean Graph Learning and Bidirectional Mamba Network for Sea Surface Temperature Forecasting.

## Our Verified Contribution

1. **Universal bidirectional-SSM complexity separation proving linear bidirectional scan cost `2 * L` is strictly smaller than quadratic self-attention `L^2` for all sequence lengths `L >= 3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AOG-Net Bidirectional Mamba Linear vs Quadratic Horizon Scaling) (Python `0/0/0`, `81f8912723d0a865`):** exact-Q/integer verification.
