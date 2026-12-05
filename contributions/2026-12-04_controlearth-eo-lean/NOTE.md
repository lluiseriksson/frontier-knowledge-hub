# ControlEarth: Controllable Ultra-High-Resolution Image Generation for Earth Observation: Constructive Lean 4 Universal Spectral-Band Resolution Scaling proving expanding RGB (`b1`) to multispectral Earth-observation bands (`b1 < b2`) over spatial grid `hw >= 1` strictly grows tensor volume `b1 * hw < b2 * hw` by exact `(b2 - b1) * hw`

- **Original Paper:** Ziqi Ye, Zepeng Xin, Zhen Zou, Danfeng Li, Ziyang Gong, Hongruixuan Chen, Di Wang, Xiaoxing Hu, Dongshuo Yin, Zhihang Zhong, Yue Zhou, Xiangyong Cao, Xue Yang, Yansheng Li, Haifeng Li, Feng Xu, Haipeng Wang, Junchi Yan, [arXiv:2612.06315](https://arxiv.org/abs/2612.06315)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f57998cf5bd45a86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_controlearth_eo.py`](src/verify_controlearth_eo.py), [`lean/ControlearthEo.lean`](lean/ControlearthEo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziqi Ye, Zepeng Xin, Zhen Zou, Danfeng Li, Ziyang Gong, Hongruixuan Chen, Di Wang, Xiaoxing Hu, Dongshuo Yin, Zhihang Zhong, Yue Zhou, Xiangyong Cao, Xue Yang, Yansheng Li, Haifeng Li, Feng Xu, Haipeng Wang, Junchi Yan ([arXiv:2612.06315](https://arxiv.org/abs/2612.06315), *ControlEarth: Controllable Ultra-High-Resolution Image Generation for Earth Observation*) study ControlEarth: Controllable Ultra-High-Resolution Image Generation for Earth Observation.

## Our Verified Contribution

1. **Universal Spectral-Band Resolution Scaling proving expanding RGB (`b1`) to multispectral Earth-observation bands (`b1 < b2`) over spatial grid `hw >= 1` strictly grows tensor volume `b1 * hw < b2 * hw` by exact `(b2 - b1) * hw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ControlEarth Multi-Spectral Ultra-High-Resolution EO Volume Scaling) (Python `0/0/0`, `f57998cf5bd45a86`):** exact-Q/integer verification.
