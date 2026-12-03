# Sweep #653 — Nearly Optimal Spectral Gaps for Random Hyperbolic Surfaces with Cusps: Constructive Lean 4 Exact Selberg 1/4 Ceiling, Gauss-Bonnet Positivity & n = o(sqrt(g)) Gap (`arXiv:2612.03584`)

- **Date (UTC):** 2026-12-03T04:38:58Z
- **Original author(s):** Yuxin He, Will Hide, Davide Macera, Joe Thomas, Yunhui Wu & Haohao Zhang ([arXiv:2612.03584](https://arxiv.org/abs/2612.03584))
- **Contribution:** `contributions/2026-12-03_random-hyperbolic-surfaces-cusps-selberg-quarter-ceiling-lean` (#637)
- **Verification:** Python `0/0/0` (`bc27df81fbafb309`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Selberg `1/4` Ceiling & Small-Cusp Spectral-Gap Threshold (Lean 4 `3/3`, `0 Classical.choice`):** proves `4*p*(q - p) + (2*p - q)^2 = q^2` (equality iff `2p = q`), Gauss-Bonnet area positivity, and `(1 + n^2)/g` gap positivity.
  - **263-Case Selberg & Small-Cusp Decay Audit (`0/0/0`):** verifies 101 spectral ceiling points, 140 hyperbolic pairs, and 22 monotone decay steps.
