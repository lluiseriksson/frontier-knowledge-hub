# Sweep #3081 — GaussLM: Real-Time 2D Gaussian Image Fitting by Learned Levenberg-Marquardt Steps on Exact Per-Gaussian Curvature: Constructive Lean 4 Universal second-order fitting savings proving reaching target PSNR in `kl <= ks` learned LM curvature steps across `I` images saves exact `I * (ks - kl)` optimization passes vs first-order descent (`arXiv:2612.03592`)

- **Date (UTC):** 2026-12-04T04:50:58Z
- **Original author(s):** \v{S}imon Tibensk\'y, Marek Van\v{c}o, Gregor Rozinaj, Ivan Min\'arik, J\'an Fridrich ([arXiv:2612.03592](https://arxiv.org/abs/2612.03592))
- **Contribution:** `contributions/2026-12-03_gausslm-2d-lm-it-lean` (#2990)
- **Verification:** Python `0/0/0` (`d9cd7aaa59b8199d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal second-order fitting savings proving reaching target PSNR in `kl <= ks` learned LM curvature steps across `I` images saves exact `I * (ks - kl)` optimization passes vs first-order descent (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GaussLM Learned Levenberg-Marquardt 2D-Gaussian Fitting Iteration Savings) (`0/0/0`):** exact arithmetic audit (`d9cd7aaa59b8199d`).
