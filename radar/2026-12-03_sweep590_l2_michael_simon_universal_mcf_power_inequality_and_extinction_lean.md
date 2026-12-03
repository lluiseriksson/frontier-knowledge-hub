# Sweep #590 — L^2 Michael-Simon Inequality & Mean Curvature Flow Extinction: Constructive Lean 4 Universal Power Inequality 2(x^n-y^n) <= n x^{n-2}(x^2-y^2) & Sharp Telescoping Extinction Bound (`arXiv:2612.02235`)

- **Date (UTC):** 2026-12-03T02:44:34Z
- **Original author(s):** Qin Deng ([arXiv:2612.02235](https://arxiv.org/abs/2612.02235))
- **Contribution:** `contributions/2026-12-03_l2-michael-simon-universal-mcf-power-inequality-and-extinction-lean` (#574)
- **Verification:** Python `0/0/0` (`3e9c9a78a73e0788`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Power Inequality `2(x^n-y^n) <= n x^{n-2}(x^2-y^2)` & Sharp MCF Extinction Bound (Lean 4 `4/4`, `0 Classical.choice`):** proves the exact `(n/2) C A_0^{2/n}` MCF extinction bound constructively for EVERY dimension `n >= 2` via telescoping squared area-radii.
  - **All-Dimension MCF & Round-Sphere Sharpness Audit (`0/0/0`):** verifies 396 power-inequality cases, 9 discrete MCF trajectories, and 42 exact round-sphere benchmarks.
