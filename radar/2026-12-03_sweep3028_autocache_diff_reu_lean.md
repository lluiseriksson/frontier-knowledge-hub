# Sweep #3028 — AutoCache: Agent-Designed Caching for Image and Video Generation: Constructive Lean 4 Universal diffusion-caching speedup identity proving reusing cached activations on `k <= T` denoising steps of backbone cost `C` reduces total cost from `T * C` to `(T - k) * C` with exact savings `k * C` (`arXiv:2612.03856`)

- **Date (UTC):** 2026-12-04T04:50:48Z
- **Original author(s):** Canyu Shen, Yang Chen, Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu ([arXiv:2612.03856](https://arxiv.org/abs/2612.03856))
- **Contribution:** `contributions/2026-12-03_autocache-diff-reu-lean` (#2937)
- **Verification:** Python `0/0/0` (`5a4913b0936618d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal diffusion-caching speedup identity proving reusing cached activations on `k <= T` denoising steps of backbone cost `C` reduces total cost from `T * C` to `(T - k) * C` with exact savings `k * C` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AutoCache Agent-Designed Diffusion Backbone-Reuse Compute Savings) (`0/0/0`):** exact arithmetic audit (`5a4913b0936618d2`).
