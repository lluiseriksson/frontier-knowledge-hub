# Sweep #658 — Non-Validity of the Szego-Weinberger Inequality for the Fractional Laplacian: Constructive Lean 4 Nonlocal Disconnected Coupling, Volume-Preserving Amplification & Mean-Zero Norm (`arXiv:2612.03641`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Vladimir Bobkov & Enea Parini ([arXiv:2612.03641](https://arxiv.org/abs/2612.03641))
- **Contribution:** `contributions/2026-12-03_fractional-laplacian-szego-weinberger-nonlocal-coupling-lean` (#642)
- **Verification:** Python `0/0/0` (`d486da1617d73adf`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Nonlocal Two-Component Coupling & Volume-Preserving Amplification (Lean 4 `3/3`, `0 Classical.choice`):** proves `0 < K*(c1 - c2)^2`, `V_0^p < (V_0 + V_b)^p` for all `p >= 1`, and mean-zero test-function norm `a*b*(a + b)`.
  - **84-Case Disconnected Gagliardo & Rescaling Audit (`0/0/0`):** verifies exact rational nonlocal Rayleigh quotients and dilation factors.
