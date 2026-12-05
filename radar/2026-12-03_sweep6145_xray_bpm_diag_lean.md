# Sweep #6145 — Diagnostics in Light Sources I: Front-end X-ray Beam Position Monitors: Constructive Lean 4 Universal Blade-Photocurrent Centering Identity proving opposing blade photocurrents `(pL, pR)` satisfy `min pL pR + Int.natAbs ((pL : Int) - (pR : Int)) = max pL pR`, achieving exact on-axis beam alignment iff balanced (`pL = pR`) (`arXiv:2612.04675`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Lorraine Bobb ([arXiv:2612.04675](https://arxiv.org/abs/2612.04675))
- **Contribution:** `contributions/2026-12-04_xray-bpm-diag-lean` (#5932)
- **Verification:** Python `0/0/0` (`15a15ed5d97cbd2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Blade-Photocurrent Centering Identity proving opposing blade photocurrents `(pL, pR)` satisfy `min pL pR + Int.natAbs ((pL : Int) - (pR : Int)) = max pL pR`, achieving exact on-axis beam alignment iff balanced (`pL = pR`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Front-End X-Ray Beam-Position-Monitor Centering Symmetry Law) (`0/0/0`):** exact arithmetic audit (`15a15ed5d97cbd2b`).
