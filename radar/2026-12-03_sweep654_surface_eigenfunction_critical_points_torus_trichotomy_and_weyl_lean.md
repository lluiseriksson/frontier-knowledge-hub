# Sweep #654 — Many Critical Points for Eigenfunctions on Closed Surfaces (Gu & Yau): Constructive Lean 4 Unique Torus Euler Trichotomy, Poincare-Hopf Morse Bound & S^2 Weyl Law (`arXiv:2612.03571`)

- **Date (UTC):** 2026-12-03T04:38:58Z
- **Original author(s):** Pingxin Gu & Shing-Tung Yau ([arXiv:2612.03571](https://arxiv.org/abs/2612.03571))
- **Contribution:** `contributions/2026-12-03_surface-eigenfunction-critical-points-torus-trichotomy-and-weyl-lean` (#638)
- **Verification:** Python `0/0/0` (`511f3ca42f6ab310`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Unique Torus `chi = 0` Trichotomy, Poincare-Hopf Morse Bound & `S^2` Weyl Law (Lean 4 `3/3`, `0 Classical.choice`):** proves `chi(Sigma_g) = 0 <-> g = 1`, `c0 + c1 + c2 >= 2g + 2`, and `sum_{l=0}^L (2l + 1) = (L + 1)^2`.
  - **326-Case Morse & `S^2` Spherical-Harmonic Audit (`0/0/0`):** verifies 275 Morse triples and 51 exact Weyl sums.
