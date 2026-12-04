# Sweep #4015 — On the Statistical Convergence of Discrete Diffusion Models: Constructive Lean 4 Universal denoising-step error law proving adding one reverse diffusion step with per-step score error `e` increments cumulative discretization error by exactly `e` (`(T + 1) * e = T * e + e`) (`arXiv:2612.01701`)

- **Date (UTC):** 2026-12-04T09:44:56Z
- **Original author(s):** Yunchen Li, Rui Qiu, Zhou Yu ([arXiv:2612.01701](https://arxiv.org/abs/2612.01701))
- **Contribution:** `contributions/2026-12-04_disc-diff-conv-step-lean` (#3915)
- **Verification:** Python `0/0/0` (`859f1251ec306361`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal denoising-step error law proving adding one reverse diffusion step with per-step score error `e` increments cumulative discretization error by exactly `e` (`(T + 1) * e = T * e + e`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Discrete Diffusion Reverse-Step Error Accumulation Identity) (`0/0/0`):** exact arithmetic audit (`859f1251ec306361`).
