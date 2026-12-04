# Plausible Is Not Executable: What Text-to-Motion Metrics Miss on a Simulated Humanoid Robot: Constructive Lean 4 Universal dynamic-feasibility separation proving zero kinematic error (`eKin = 0`) does NOT imply physical executability whenever joint torque exceeds actuator limit (`tauMax < tau`)

- **Original Paper:** Saeed Ghorbani, [arXiv:2612.00551](https://arxiv.org/abs/2612.00551)
- **Date (UTC):** 2026-12-04T02:34:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f81e255aa8eb3691`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_humanoid_exec_gap.py`](src/verify_humanoid_exec_gap.py), [`lean/HumanoidExecGap.lean`](lean/HumanoidExecGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saeed Ghorbani ([arXiv:2612.00551](https://arxiv.org/abs/2612.00551), *Plausible Is Not Executable: What Text-to-Motion Metrics Miss on a Simulated Humanoid Robot*) study Plausible Is Not Executable: What Text-to-Motion Metrics Miss on a Simulated Humanoid Robot.

## Our Verified Contribution

1. **Universal dynamic-feasibility separation proving zero kinematic error (`eKin = 0`) does NOT imply physical executability whenever joint torque exceeds actuator limit (`tauMax < tau`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Humanoid Robot Kinematic Plausibility vs Dynamic Executability Separation) (Python `0/0/0`, `f81e255aa8eb3691`):** exact-Q/integer verification.
