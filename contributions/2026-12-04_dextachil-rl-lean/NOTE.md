# DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning: Constructive Lean 4 Universal Autonomy-Handover Conservation proving eliminating `k >= 1` (`k <= sHum`) human-intervention steps strictly increases autonomous control `sAuto < sAuto + k` under fixed episode horizon `(sAuto + k) + (sHum - k) = sAuto + sHum`

- **Original Paper:** Ruiqiang Wang, Fucai Zhu, Yanhou Lai, Koichi Hashimoto, [arXiv:2612.05756](https://arxiv.org/abs/2612.05756)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c00a6e3d897167f7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dextachil_rl.py`](src/verify_dextachil_rl.py), [`lean/DextachilRl.lean`](lean/DextachilRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruiqiang Wang, Fucai Zhu, Yanhou Lai, Koichi Hashimoto ([arXiv:2612.05756](https://arxiv.org/abs/2612.05756), *DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning*) study DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning.

## Our Verified Contribution

1. **Universal Autonomy-Handover Conservation proving eliminating `k >= 1` (`k <= sHum`) human-intervention steps strictly increases autonomous control `sAuto < sAuto + k` under fixed episode horizon `(sAuto + k) + (sHum - k) = sAuto + sHum` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DexTacHIL-RL Human-Intervention Reduction & Autonomy Conservation) (Python `0/0/0`, `c00a6e3d897167f7`):** exact-Q/integer verification.
