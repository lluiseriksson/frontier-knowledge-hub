# On the Statistical Convergence of Discrete Diffusion Models: Constructive Lean 4 Universal denoising-step error law proving adding one reverse diffusion step with per-step score error `e` increments cumulative discretization error by exactly `e` (`(T + 1) * e = T * e + e`)

- **Original Paper:** Yunchen Li, Rui Qiu, Zhou Yu, [arXiv:2612.01701](https://arxiv.org/abs/2612.01701)
- **Date (UTC):** 2026-12-04T09:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`859f1251ec306361`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disc_diff_conv_step.py`](src/verify_disc_diff_conv_step.py), [`lean/DiscDiffConvStep.lean`](lean/DiscDiffConvStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunchen Li, Rui Qiu, Zhou Yu ([arXiv:2612.01701](https://arxiv.org/abs/2612.01701), *On the Statistical Convergence of Discrete Diffusion Models*) study On the Statistical Convergence of Discrete Diffusion Models.

## Our Verified Contribution

1. **Universal denoising-step error law proving adding one reverse diffusion step with per-step score error `e` increments cumulative discretization error by exactly `e` (`(T + 1) * e = T * e + e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Discrete Diffusion Reverse-Step Error Accumulation Identity) (Python `0/0/0`, `859f1251ec306361`):** exact-Q/integer verification.
