# Sweep #4058 — Make Diffusion Models Quasi-Autoregressive for 3D Reconstruction: Constructive Lean 4 Universal quasi-AR block speedup proving generating `2 <= K` 3D views jointly per autoregressive stage across `1 <= S` stages requires strictly fewer sequential passes than purely view-by-view generation (`S < S * K`) (`arXiv:2612.01566`)

- **Date (UTC):** 2026-12-04T09:45:05Z
- **Original author(s):** Junjia Han, Liang Han ([arXiv:2612.01566](https://arxiv.org/abs/2612.01566))
- **Contribution:** `contributions/2026-12-04_quasi-ar-3d-diff-lean` (#3958)
- **Verification:** Python `0/0/0` (`cb3b496cea249135`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal quasi-AR block speedup proving generating `2 <= K` 3D views jointly per autoregressive stage across `1 <= S` stages requires strictly fewer sequential passes than purely view-by-view generation (`S < S * K`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quasi-Autoregressive 3D-Diffusion Block-Stage Speedup) (`0/0/0`):** exact arithmetic audit (`cb3b496cea249135`).
