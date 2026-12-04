# Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure: Constructive Lean 4 Universal metric loop-closure criterion proving a closed three-leg UWB trajectory `(d1, d2, d3)` has zero net displacement (`d1 + d2 + d3 = 0`) if and only if the return leg equals the exact negative sum of the outbound legs (`d3 = -(d1 + d2)`)

- **Original Paper:** Thomas Vreys, Anton Lambrecht, Adelina Giurea, Jono Vanhie-Van Gerwen, Jeroen Hoebeke, Eli De Poorter, [arXiv:2612.01307](https://arxiv.org/abs/2612.01307)
- **Date (UTC):** 2026-12-04T09:45:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f77672ee339c85b6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uwb_radar_loop_slam.py`](src/verify_uwb_radar_loop_slam.py), [`lean/UwbRadarLoopSlam.lean`](lean/UwbRadarLoopSlam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas Vreys, Anton Lambrecht, Adelina Giurea, Jono Vanhie-Van Gerwen, Jeroen Hoebeke, Eli De Poorter ([arXiv:2612.01307](https://arxiv.org/abs/2612.01307), *Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure*) study Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure.

## Our Verified Contribution

1. **Universal metric loop-closure criterion proving a closed three-leg UWB trajectory `(d1, d2, d3)` has zero net displacement (`d1 + d2 + d3 = 0`) if and only if the return leg equals the exact negative sum of the outbound legs (`d3 = -(d1 + d2)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anchorless UWB-Radar SLAM Metric Loop-Closure Conservation) (Python `0/0/0`, `f77672ee339c85b6`):** exact-Q/integer verification.
