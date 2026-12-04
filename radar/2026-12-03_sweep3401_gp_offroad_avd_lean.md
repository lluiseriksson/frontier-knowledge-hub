# Sweep #3401 — Risk-Aware Off-Road Obstacle Avoidance With Coherent Gaussian-Process Sampling: Constructive Lean 4 Universal collision-avoidance bound proving maintaining obstacle distance `rVeh + rSafe <= dObs` with positive risk buffer `1 <= rSafe` strictly prevents vehicle contact (`rVeh < dObs`) and guarantees `rSafe <= dObs - rVeh` (`arXiv:2612.02311`)

- **Date (UTC):** 2026-12-04T07:16:53Z
- **Original author(s):** Nobuaki Aoki, Hojin Lee, Stefan Sosnowski, Sandra Hirche ([arXiv:2612.02311](https://arxiv.org/abs/2612.02311))
- **Contribution:** `contributions/2026-12-03_gp-offroad-avd-lean` (#3300)
- **Verification:** Python `0/0/0` (`e13c7aeafd973517`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal collision-avoidance bound proving maintaining obstacle distance `rVeh + rSafe <= dObs` with positive risk buffer `1 <= rSafe` strictly prevents vehicle contact (`rVeh < dObs`) and guarantees `rSafe <= dObs - rVeh` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Risk-Aware Off-Road Obstacle-Avoidance Positive Safety-Clearance Bound) (`0/0/0`):** exact arithmetic audit (`e13c7aeafd973517`).
