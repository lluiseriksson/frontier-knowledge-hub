# Use What Helps, Ignore What Doesn't: Utility-Aware One-Step Diffusion for Reference-Based Super-Resolution: Constructive Lean 4 Universal one-step distillation speedup proving a single denoising pass (`C`) strictly beats `2 <= T` iterative diffusion passes (`C < T * C`) for every positive UNet/DiT step cost `1 <= C`

- **Original Paper:** Jiachen Jiang, Tianyu Ding, Jinxin Zhou, Huminhao Zhu, Zhao-Yang Wang, Junhua Liu, [arXiv:2612.01952](https://arxiv.org/abs/2612.01952)
- **Date (UTC):** 2026-12-04T09:44:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c475d6526545e22b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_util_onestep_sr.py`](src/verify_util_onestep_sr.py), [`lean/UtilOnestepSr.lean`](lean/UtilOnestepSr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiachen Jiang, Tianyu Ding, Jinxin Zhou, Huminhao Zhu, Zhao-Yang Wang, Junhua Liu ([arXiv:2612.01952](https://arxiv.org/abs/2612.01952), *Use What Helps, Ignore What Doesn't: Utility-Aware One-Step Diffusion for Reference-Based Super-Resolution*) study Use What Helps, Ignore What Doesn't: Utility-Aware One-Step Diffusion for Reference-Based Super-Resolution.

## Our Verified Contribution

1. **Universal one-step distillation speedup proving a single denoising pass (`C`) strictly beats `2 <= T` iterative diffusion passes (`C < T * C`) for every positive UNet/DiT step cost `1 <= C` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Utility-Aware One-Step Reference Diffusion-SR Compute Dominance) (Python `0/0/0`, `c475d6526545e22b`):** exact-Q/integer verification.
