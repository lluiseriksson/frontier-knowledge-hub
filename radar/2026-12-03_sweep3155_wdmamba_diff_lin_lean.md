# Sweep #3155 — WD-Mamba: A W-Mamba Diffusion Model for Enhancing Image Synthesis: Constructive Lean 4 Universal linear-vs-quadratic scaling theorem proving that for any high-resolution token count `N >= 2`, linear state-space cost `N` is strictly smaller than quadratic self-attention `N * N` by exact margin `N * (N - 1) >= 2` (`arXiv:2612.03254`)

- **Date (UTC):** 2026-12-04T04:51:12Z
- **Original author(s):** Lakshmikar Reddy Polamreddy, Junhui Li, Jialu Li, Youshan Zhang ([arXiv:2612.03254](https://arxiv.org/abs/2612.03254))
- **Contribution:** `contributions/2026-12-03_wdmamba-diff-lin-lean` (#3064)
- **Verification:** Python `0/0/0` (`e5c8201e4fccf129`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal linear-vs-quadratic scaling theorem proving that for any high-resolution token count `N >= 2`, linear state-space cost `N` is strictly smaller than quadratic self-attention `N * N` by exact margin `N * (N - 1) >= 2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (WD-Mamba High-Resolution Linear-SSM vs Quadratic-Attention Token Scaling Bound) (`0/0/0`):** exact arithmetic audit (`e5c8201e4fccf129`).
