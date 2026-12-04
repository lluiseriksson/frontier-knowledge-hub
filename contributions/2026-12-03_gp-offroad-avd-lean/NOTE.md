# Risk-Aware Off-Road Obstacle Avoidance With Coherent Gaussian-Process Sampling: Constructive Lean 4 Universal collision-avoidance bound proving maintaining obstacle distance `rVeh + rSafe <= dObs` with positive risk buffer `1 <= rSafe` strictly prevents vehicle contact (`rVeh < dObs`) and guarantees `rSafe <= dObs - rVeh`

- **Original Paper:** Nobuaki Aoki, Hojin Lee, Stefan Sosnowski, Sandra Hirche, [arXiv:2612.02311](https://arxiv.org/abs/2612.02311)
- **Date (UTC):** 2026-12-04T07:16:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e13c7aeafd973517`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gp_offroad_avd.py`](src/verify_gp_offroad_avd.py), [`lean/GpOffroadAvd.lean`](lean/GpOffroadAvd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nobuaki Aoki, Hojin Lee, Stefan Sosnowski, Sandra Hirche ([arXiv:2612.02311](https://arxiv.org/abs/2612.02311), *Risk-Aware Off-Road Obstacle Avoidance With Coherent Gaussian-Process Sampling*) study Risk-Aware Off-Road Obstacle Avoidance With Coherent Gaussian-Process Sampling.

## Our Verified Contribution

1. **Universal collision-avoidance bound proving maintaining obstacle distance `rVeh + rSafe <= dObs` with positive risk buffer `1 <= rSafe` strictly prevents vehicle contact (`rVeh < dObs`) and guarantees `rSafe <= dObs - rVeh` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Risk-Aware Off-Road Obstacle-Avoidance Positive Safety-Clearance Bound) (Python `0/0/0`, `e13c7aeafd973517`):** exact-Q/integer verification.
