# Sweep #5357 — Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling: Constructive Lean 4 Universal Linear-vs-Quadratic Long-Context Crossover proving that once context length `L >= 1` exceeds diffusion denoising steps `S` (`S < L`), linear-cost diffusion `L * S` strictly undercuts quadratic attention `L * L` (`arXiv:2612.05460`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jiaquan Zhang, Yunbo Long, Pengze Li, Zihang Zeng, Xi Chen ([arXiv:2612.05460](https://arxiv.org/abs/2612.05460))
- **Contribution:** `contributions/2026-12-04_lin-diff-lctx-lean` (#5193)
- **Verification:** Python `0/0/0` (`fb12b66fa5464ca8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Linear-vs-Quadratic Long-Context Crossover proving that once context length `L >= 1` exceeds diffusion denoising steps `S` (`S < L`), linear-cost diffusion `L * S` strictly undercuts quadratic attention `L * L` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Linear-Cost Long-Context Diffusion Language Model Crossover Dominance) (`0/0/0`):** exact arithmetic audit (`fb12b66fa5464ca8`).
