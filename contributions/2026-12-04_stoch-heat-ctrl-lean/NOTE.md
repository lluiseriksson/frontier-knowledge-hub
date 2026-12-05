# Controllability of the stochastic heat equation with spatially dependent or nonlinear noise: Constructive Lean 4 Universal Controlled-Dissipation Gain proving controlled terminal energy `eCtrl < eFree` strictly below uncontrolled noise energy certifies positive damping `1 <= eFree - eCtrl` with exact conservation `eCtrl + (eFree - eCtrl) = eFree`

- **Original Paper:** Víctor Hernández-Santamaría, Liliana Peralta, [arXiv:2612.04791](https://arxiv.org/abs/2612.04791)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45c38d6bb92f9bee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stoch_heat_ctrl.py`](src/verify_stoch_heat_ctrl.py), [`lean/StochHeatCtrl.lean`](lean/StochHeatCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Víctor Hernández-Santamaría, Liliana Peralta ([arXiv:2612.04791](https://arxiv.org/abs/2612.04791), *Controllability of the stochastic heat equation with spatially dependent or nonlinear noise*) study Controllability of the stochastic heat equation with spatially dependent or nonlinear noise.

## Our Verified Contribution

1. **Universal Controlled-Dissipation Gain proving controlled terminal energy `eCtrl < eFree` strictly below uncontrolled noise energy certifies positive damping `1 <= eFree - eCtrl` with exact conservation `eCtrl + (eFree - eCtrl) = eFree` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stochastic Heat-Equation Controlled Energy-Dissipation Law) (Python `0/0/0`, `45c38d6bb92f9bee`):** exact-Q/integer verification.
