# Sweep #595 — SNAIL vs Fluxonium/Blochnium Josephson Parametric Amplifiers: Constructive Lean 4 beta_L < 1 Kerr-Free Stability Window, 3-Wave Elimination & 1/M^2 Array Dilution (`arXiv:2612.02174`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Ahmad Salmanogli ([arXiv:2612.02174](https://arxiv.org/abs/2612.02174))
- **Contribution:** `contributions/2026-12-03_snail-josephson-array-kerr-cancellation-and-m2-dilution-lean` (#579)
- **Verification:** Python `0/0/0` (`58102d4333728e8e`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **SNAIL `beta_L < 1` Kerr-Free Window & `1/M^2` Array Dilution (Lean 4 `4/4`, `0 Classical.choice`):** proves `c2 > 0 iff beta_L < 1`, bare Kerr zero `beta_L = 1/N^2` inside `(0, 1)` for all `N >= 2`, 3-wave elimination, and exact `1/M^2` dressed Kerr dilution.
  - **Exact Josephson Loop & Array Audit (`0/0/0`):** verifies `N = 2..11` regimes, SNAIL `beta_L = 9/20`, 27 equilibrium identities, and exact `16x` dilution `M=5` vs `M=20`.
