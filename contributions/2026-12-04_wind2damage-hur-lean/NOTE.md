# Wind2Damage: Physics-Informed Dual-Task Learning for Pre-Landfall Prediction of Hurricane Wind-Induced Building Damage: Constructive Lean 4 Universal Quadratic Aerodynamic Load Scaling proving higher hurricane wind speed `v1 < v2` strictly raises scaled wind pressure `rho * (v1 * v1) < rho * (v2 * v2)` for any positive air density `1 <= rho`

- **Original Paper:** Bo Li, Junwei Ma, Samuel Brody, Xiangpeng Li, Ali Mostafavi, [arXiv:2612.06178](https://arxiv.org/abs/2612.06178)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`528f4cc3432ed202`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wind2damage_hur.py`](src/verify_wind2damage_hur.py), [`lean/Wind2damageHur.lean`](lean/Wind2damageHur.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bo Li, Junwei Ma, Samuel Brody, Xiangpeng Li, Ali Mostafavi ([arXiv:2612.06178](https://arxiv.org/abs/2612.06178), *Wind2Damage: Physics-Informed Dual-Task Learning for Pre-Landfall Prediction of Hurricane Wind-Induced Building Damage*) study Wind2Damage: Physics-Informed Dual-Task Learning for Pre-Landfall Prediction of Hurricane Wind-Induced Building Damage.

## Our Verified Contribution

1. **Universal Quadratic Aerodynamic Load Scaling proving higher hurricane wind speed `v1 < v2` strictly raises scaled wind pressure `rho * (v1 * v1) < rho * (v2 * v2)` for any positive air density `1 <= rho` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wind2Damage Hurricane Quadratic Dynamic-Pressure Velocity Scaling) (Python `0/0/0`, `528f4cc3432ed202`):** exact-Q/integer verification.
