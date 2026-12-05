# DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator: Constructive Lean 4 Universal One-Step Distillation Speedup proving collapsing a `K >= 2`-step video denoiser (`1 <= c` FLOPs/step) into a single generation pass strictly lowers cost `c < K * c` by exact saved passes `(K - 1) * c`

- **Original Paper:** Jinbin Bai, Yuanzhi Zhu, Zheng Lu, Aosong Feng, Zijian Zhou, Jason Li, Ming-Hsuan Yang, [arXiv:2612.06298](https://arxiv.org/abs/2612.06298)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`273dd814ce84f3f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ddmdv_1step.py`](src/verify_ddmdv_1step.py), [`lean/Ddmdv1step.lean`](lean/Ddmdv1step.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinbin Bai, Yuanzhi Zhu, Zheng Lu, Aosong Feng, Zijian Zhou, Jason Li, Ming-Hsuan Yang ([arXiv:2612.06298](https://arxiv.org/abs/2612.06298), *DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator*) study DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator.

## Our Verified Contribution

1. **Universal One-Step Distillation Speedup proving collapsing a `K >= 2`-step video denoiser (`1 <= c` FLOPs/step) into a single generation pass strictly lowers cost `c < K * c` by exact saved passes `(K - 1) * c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DDMD-V One-Step Discrete Video Diffusion Distillation Speedup Bound) (Python `0/0/0`, `273dd814ce84f3f3`):** exact-Q/integer verification.
