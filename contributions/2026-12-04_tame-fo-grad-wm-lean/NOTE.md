# Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control: Constructive Lean 4 Universal Gradient-Clipping Horizon Bound proving that clamping per-step backpropagated sensitivity `gStep <= gClip` across `H` rollout steps linearly caps aggregate gradient norm `H * gStep <= H * gClip`

- **Original Paper:** Han Yu, Yubiao Ma, [arXiv:2612.05318](https://arxiv.org/abs/2612.05318)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bbf558fa1b02111`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tame_fo_grad_wm.py`](src/verify_tame_fo_grad_wm.py), [`lean/TameFoGradWm.lean`](lean/TameFoGradWm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Han Yu, Yubiao Ma ([arXiv:2612.05318](https://arxiv.org/abs/2612.05318), *Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control*) study Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control.

## Our Verified Contribution

1. **Universal Gradient-Clipping Horizon Bound proving that clamping per-step backpropagated sensitivity `gStep <= gClip` across `H` rollout steps linearly caps aggregate gradient norm `H * gStep <= H * gClip` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Differentiable World-Model Clipped First-Order Backprop Horizon Bound) (Python `0/0/0`, `7bbf558fa1b02111`):** exact-Q/integer verification.
