# Sweep #4085 — Unified 4D Reconstructor: Feed-Forward Dynamic Scene Reconstruction from Monocular Video with State Space Models: Constructive Lean 4 Universal linear-SSM video speedup proving whenever video frame count exceeds fixed SSM state width (`s < T`, `1 <= T`), linear-time state-space mixing `T * s` strictly beats quadratic frame-to-frame attention `T * T` (`T * s < T * T`) (`arXiv:2612.01487`)

- **Date (UTC):** 2026-12-04T09:45:11Z
- **Original author(s):** Masahiro Ogawa, Qi An, Atsushi Yamashita ([arXiv:2612.01487](https://arxiv.org/abs/2612.01487))
- **Contribution:** `contributions/2026-12-04_u4dr-ssm-linear-lean` (#3985)
- **Verification:** Python `0/0/0` (`8bfe1ea806e372ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal linear-SSM video speedup proving whenever video frame count exceeds fixed SSM state width (`s < T`, `1 <= T`), linear-time state-space mixing `T * s` strictly beats quadratic frame-to-frame attention `T * T` (`T * s < T * T`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Unified 4D-Reconstructor Linear-SSM vs Quadratic-Attention Dominance) (`0/0/0`):** exact arithmetic audit (`8bfe1ea806e372ec`).
