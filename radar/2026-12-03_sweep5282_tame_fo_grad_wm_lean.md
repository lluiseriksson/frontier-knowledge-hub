# Sweep #5282 — Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control: Constructive Lean 4 Universal Gradient-Clipping Horizon Bound proving that clamping per-step backpropagated sensitivity `gStep <= gClip` across `H` rollout steps linearly caps aggregate gradient norm `H * gStep <= H * gClip` (`arXiv:2612.05318`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Han Yu, Yubiao Ma ([arXiv:2612.05318](https://arxiv.org/abs/2612.05318))
- **Contribution:** `contributions/2026-12-04_tame-fo-grad-wm-lean` (#5118)
- **Verification:** Python `0/0/0` (`7bbf558fa1b02111`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Gradient-Clipping Horizon Bound proving that clamping per-step backpropagated sensitivity `gStep <= gClip` across `H` rollout steps linearly caps aggregate gradient norm `H * gStep <= H * gClip` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Differentiable World-Model Clipped First-Order Backprop Horizon Bound) (`0/0/0`):** exact arithmetic audit (`7bbf558fa1b02111`).
