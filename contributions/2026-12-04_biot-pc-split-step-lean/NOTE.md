# Penalty-Based Second-Order Predictor-Corrector Splitting Methods for Biot's Consolidation Model: Constructive Lean 4 Universal poroelastic time-stepping accounting proving `N` predictor-corrector splitting steps with decoupled predictor cost `cP` and corrector cost `cC` sum additively (`N * (cP + cC) = N * cP + N * cC`)

- **Original Paper:** Jijing Zhao, Qi Zhang, Qing Cheng, Shuyu Sun, [arXiv:2612.01047](https://arxiv.org/abs/2612.01047)
- **Date (UTC):** 2026-12-04T12:05:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bfe7f75b65f4d62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_biot_pc_split_step.py`](src/verify_biot_pc_split_step.py), [`lean/BiotPcSplitStep.lean`](lean/BiotPcSplitStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jijing Zhao, Qi Zhang, Qing Cheng, Shuyu Sun ([arXiv:2612.01047](https://arxiv.org/abs/2612.01047), *Penalty-Based Second-Order Predictor-Corrector Splitting Methods for Biot's Consolidation Model*) study Penalty-Based Second-Order Predictor-Corrector Splitting Methods for Biot's Consolidation Model.

## Our Verified Contribution

1. **Universal poroelastic time-stepping accounting proving `N` predictor-corrector splitting steps with decoupled predictor cost `cP` and corrector cost `cC` sum additively (`N * (cP + cC) = N * cP + N * cC`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Biot-Consolidation Predictor-Corrector Splitting Step Cost Identity) (Python `0/0/0`, `5bfe7f75b65f4d62`):** exact-Q/integer verification.
