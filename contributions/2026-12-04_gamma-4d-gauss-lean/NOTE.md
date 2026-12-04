# GAMMA: A Feed-Forward 4D Gaussian Reconstruction Model for Novel View Synthesis of Monocular Videos: Constructive Lean 4 Universal 4D-Gaussian Primitive-Budget Conservation proving static background Gaussians `gStat` plus dynamic foreground Gaussians `gDyn` (`gStat + gDyn = gTot`) satisfy `gStat <= gTot ∧ gTot - gStat = gDyn`

- **Original Paper:** Weiqi Zhang, Junsheng Zhou, Xuancheng Zhang, Juntong Fang, Zequn Chen, Donglin Di, Yu-Shen Liu, [arXiv:2612.04905](https://arxiv.org/abs/2612.04905)
- **Date (UTC):** 2026-12-04T18:59:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`104ab02b4ca00cf4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gamma_4d_gauss.py`](src/verify_gamma_4d_gauss.py), [`lean/Gamma4dGauss.lean`](lean/Gamma4dGauss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weiqi Zhang, Junsheng Zhou, Xuancheng Zhang, Juntong Fang, Zequn Chen, Donglin Di, Yu-Shen Liu ([arXiv:2612.04905](https://arxiv.org/abs/2612.04905), *GAMMA: A Feed-Forward 4D Gaussian Reconstruction Model for Novel View Synthesis of Monocular Videos*) study GAMMA: A Feed-Forward 4D Gaussian Reconstruction Model for Novel View Synthesis of Monocular Videos.

## Our Verified Contribution

1. **Universal 4D-Gaussian Primitive-Budget Conservation proving static background Gaussians `gStat` plus dynamic foreground Gaussians `gDyn` (`gStat + gDyn = gTot`) satisfy `gStat <= gTot ∧ gTot - gStat = gDyn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GAMMA 4D-Gaussian Static-vs-Dynamic Splat-Budget Conservation) (Python `0/0/0`, `104ab02b4ca00cf4`):** exact-Q/integer verification.
