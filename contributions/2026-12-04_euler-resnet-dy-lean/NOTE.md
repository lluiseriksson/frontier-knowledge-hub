# What Extra Euler Steps Reveal About Residual Networks: Feature Dynamics in Weight-Tied and Untied Stages: Constructive Lean 4 Universal Weight-Tied Euler-Stage Savings proving unrolling a weight-tied residual block (`1 <= p`) across `L >= 2` Euler steps strictly uses fewer parameters than an untied stage `p < L * p`, saving exact `(L - 1) * p`

- **Original Paper:** Jaume Ivars Grimalt, [arXiv:2612.06303](https://arxiv.org/abs/2612.06303)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62ff29566408bd7a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_euler_resnet_dy.py`](src/verify_euler_resnet_dy.py), [`lean/EulerResnetDy.lean`](lean/EulerResnetDy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaume Ivars Grimalt ([arXiv:2612.06303](https://arxiv.org/abs/2612.06303), *What Extra Euler Steps Reveal About Residual Networks: Feature Dynamics in Weight-Tied and Untied Stages*) study What Extra Euler Steps Reveal About Residual Networks: Feature Dynamics in Weight-Tied and Untied Stages.

## Our Verified Contribution

1. **Universal Weight-Tied Euler-Stage Savings proving unrolling a weight-tied residual block (`1 <= p`) across `L >= 2` Euler steps strictly uses fewer parameters than an untied stage `p < L * p`, saving exact `(L - 1) * p` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Weight-Tied vs Untied ResNet Extra-Euler-Step Parameter Savings) (Python `0/0/0`, `62ff29566408bd7a`):** exact-Q/integer verification.
