# Sweep #4972 — Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation: Constructive Lean 4 Universal Training-Shift Recovery Identity proving that subtracting an exact training-induced logit bias `b` from shifted scores `(z1 + b)` and `(z2 + b)` exactly recovers original scores `(z1 + b) - b = z1` and preserves all pairwise score margins `(z1 + b) - (z2 + b) = z1 - z2` (`arXiv:2612.04920`)

- **Date (UTC):** 2026-12-04T18:59:40Z
- **Original author(s):** Ruijie Wang, Bowen Fan, Tarcisio Mendes de Farias, Ana-Claudia Sima, Michael Krauthammer ([arXiv:2612.04920](https://arxiv.org/abs/2612.04920))
- **Contribution:** `contributions/2026-12-04_recenter-selfdist-lean` (#4826)
- **Verification:** Python `0/0/0` (`383a33a5271c998e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Training-Shift Recovery Identity proving that subtracting an exact training-induced logit bias `b` from shifted scores `(z1 + b)` and `(z2 + b)` exactly recovers original scores `(z1 + b) - b = z1` and preserves all pairwise score margins `(z1 + b) - (z2 + b) = z1 - z2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Privileged On-Policy Self-Distillation Inference-Time Shift Recentering Identity) (`0/0/0`):** exact arithmetic audit (`383a33a5271c998e`).
