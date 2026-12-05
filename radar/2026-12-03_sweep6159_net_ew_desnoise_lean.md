# Sweep #6159 — Improving early warning in network dynamics by adding designed dynamical noise: Constructive Lean 4 Universal Early-Warning Sensitivity Gain proving structured noise that lifts per-window susceptibility `sBase < sDes` over `1 <= nWin` monitoring windows strictly raises cumulative warning power `nWin * sBase < nWin * sDes` by exact `nWin * (sDes - sBase)`. (`arXiv:2612.05058`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Esteban Vargas-Bernal, Naoki Masuda ([arXiv:2612.05058](https://arxiv.org/abs/2612.05058))
- **Contribution:** `contributions/2026-12-04_net-ew-desnoise-lean` (#5946)
- **Verification:** Python `0/0/0` (`e532e8925a9c7749`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Early-Warning Sensitivity Gain proving structured noise that lifts per-window susceptibility `sBase < sDes` over `1 <= nWin` monitoring windows strictly raises cumulative warning power `nWin * sBase < nWin * sDes` by exact `nWin * (sDes - sBase)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Designed Dynamical Noise Network Early-Warning Signal Gain) (`0/0/0`):** exact arithmetic audit (`e532e8925a9c7749`).
