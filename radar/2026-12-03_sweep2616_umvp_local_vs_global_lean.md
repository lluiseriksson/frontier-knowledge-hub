# Sweep #2616 — U-MVP: Encode Locally, Decode Globally for Feed-Forward 3D Gaussian Splatting: Constructive Lean 4 Universal exact V-fold attention factorization `(v * n)^2 = v * (v * n^2)` proving per-view local encoding saves a strict factor `v` over full cross-view attention for every `v >= 2, n >= 1` (`arXiv:2612.04098`)

- **Date (UTC):** 2026-12-04T02:34:19Z
- **Original author(s):** Seungkwon Yang, Gyeongjin Kang, Hwasik Jeong, Byeongjin Kang, Hyeongbhin Cho, Eunbyung Park ([arXiv:2612.04098](https://arxiv.org/abs/2612.04098))
- **Contribution:** `contributions/2026-12-03_umvp-local-vs-global-lean` (#2541)
- **Verification:** Python `0/0/0` (`07363d769e26fa65`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal exact V-fold attention factorization `(v * n)^2 = v * (v * n^2)` proving per-view local encoding saves a strict factor `v` over full cross-view attention for every `v >= 2, n >= 1` (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (U-MVP Local Per-View Encoding V-Fold Attention Savings vs Global Cross-View) (`0/0/0`):** exact arithmetic audit (`07363d769e26fa65`).
