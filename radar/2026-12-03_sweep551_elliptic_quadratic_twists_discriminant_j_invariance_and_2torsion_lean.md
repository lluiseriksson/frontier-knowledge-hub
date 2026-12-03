# Sweep #551 — Moments of Integral Points on Quadratic Twists of Elliptic Curves: Constructive Lean 4 Discriminant Scaling, j-Invariance, 2-Torsion Persistence & Square-Twist Iso (`arXiv:2612.01601`)

- **Date (UTC):** 2026-12-03T01:47:29Z
- **Original author(s):** Seokhyun Choi ([arXiv:2612.01601](https://arxiv.org/abs/2612.01601))
- **Contribution:** `contributions/2026-12-03_elliptic-quadratic-twists-discriminant-j-invariance-and-2torsion-lean` (#535)
- **Verification:** Python `0/0/0` (`57039f0b7d425b13`), Lean 4.36.0 `3/3` (`[propext]` only, `0 Classical.choice`)
- **Key verified results:**
  - **Elliptic Quadratic-Twist Algebra & 2-Torsion Persistence (Lean 4 `3/3`, `[propext]` only, `0 Classical.choice`):** proves `Δ(E_D) = D^6 Δ(E)`, exact `j`-invariance, twist composition, universal `(D x, 0) ∈ E_D[2]` persistence, and `(k^2 x, k^3 y) ∈ E_{k^2}`.
  - **1,569-Check Quadratic-Twist Audit (`0/0/0`):** verifies 1,062 `Δ/j`, 192 composition, 270 2-torsion, and 45 square-twist checks.
