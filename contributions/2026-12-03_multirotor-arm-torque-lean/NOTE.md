# Geometric Adaptive Control of Fully Actuated Multirotors with Uncertain Rotor Configurations and Aerodynamics: Constructive Lean 4 Universal rotor moment-arm torque-allocation theorem (`τ = r * F`, `F > 0`, `r1 < r2`)

- **Original Paper:** Ahmed Ali, Ayham Alharbat, Chiara Gabellieri, Antonio Franchi, [arXiv:2612.03851](https://arxiv.org/abs/2612.03851)
- **Date (UTC):** 2026-12-03T22:41:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3615ed9ee3764399`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multirotor_arm_torque.py`](src/verify_multirotor_arm_torque.py), [`lean/MultirotorArmTorque.lean`](lean/MultirotorArmTorque.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ahmed Ali, Ayham Alharbat, Chiara Gabellieri, Antonio Franchi ([arXiv:2612.03851](https://arxiv.org/abs/2612.03851), *Geometric Adaptive Control of Fully Actuated Multirotors with Uncertain Rotor Configurations and Aerodynamics*) study Geometric Adaptive Control of Fully Actuated Multirotors with Uncertain Rotor Configurations and Aerodynamics.

## Our Verified Contribution

1. **Universal rotor moment-arm torque-allocation theorem (`τ = r * F`, `F > 0`, `r1 < r2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fully Actuated Multirotor Geometric Adaptive Control: Moment-Arm Torque Law) (Python `0/0/0`, `3615ed9ee3764399`):** exact-Q/integer verification.
