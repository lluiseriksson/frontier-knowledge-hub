# PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving: Constructive Lean 4 Universal actuator-saturation closure proving that any planned acceleration `a` satisfying the physics-aware envelope `-aMax <= a <= aMax` passes through the execution clamp `max (-aMax) (min aMax a)` with zero planning-to-execution clipping error

- **Original Paper:** Zhuding Liang, Tianyi Yan, Xingtai Gui, Jikai Wang, Jiahao Gong, Feiyang Tan, [arXiv:2612.03194](https://arxiv.org/abs/2612.03194)
- **Date (UTC):** 2026-12-04T02:34:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`56ece0f0b0b28302`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pacr_phys_feas_gap.py`](src/verify_pacr_phys_feas_gap.py), [`lean/PacrPhysFeasGap.lean`](lean/PacrPhysFeasGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuding Liang, Tianyi Yan, Xingtai Gui, Jikai Wang, Jiahao Gong, Feiyang Tan ([arXiv:2612.03194](https://arxiv.org/abs/2612.03194), *PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving*) study PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving.

## Our Verified Contribution

1. **Universal actuator-saturation closure proving that any planned acceleration `a` satisfying the physics-aware envelope `-aMax <= a <= aMax` passes through the execution clamp `max (-aMax) (min aMax a)` with zero planning-to-execution clipping error (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PACR Physics-Aware Actuation Feasibility Zero-Clipping Identity) (Python `0/0/0`, `56ece0f0b0b28302`):** exact-Q/integer verification.
