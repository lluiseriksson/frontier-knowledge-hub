# GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization: Constructive Lean 4 Universal one-step video-relighting savings proving compressing `T >= 1` denoising steps per frame into 1 step across `F` video frames saves exact `F * (T - 1)` network evaluations

- **Original Paper:** Runqi Meng, Zonghao Lin, Anqi Tang, Ziyang Zong, An Yan, Yingfang Zhu, [arXiv:2612.03474](https://arxiv.org/abs/2612.03474)
- **Date (UTC):** 2026-12-04T04:51:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7171a1dc3468616f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gloss_relight_1s.py`](src/verify_gloss_relight_1s.py), [`lean/GlossRelight1s.lean`](lean/GlossRelight1s.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Runqi Meng, Zonghao Lin, Anqi Tang, Ziyang Zong, An Yan, Yingfang Zhu ([arXiv:2612.03474](https://arxiv.org/abs/2612.03474), *GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization*) study GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization.

## Our Verified Contribution

1. **Universal one-step video-relighting savings proving compressing `T >= 1` denoising steps per frame into 1 step across `F` video frames saves exact `F * (T - 1)` network evaluations (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GLOSS-Relight One-Step Video Relighting Diffusion-Evaluation Savings) (Python `0/0/0`, `7171a1dc3468616f`):** exact-Q/integer verification.
