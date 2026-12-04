# WARM-T: A Whole Arm Teleoperation Framework for Dexterous Manipulation and Robot Learning: Constructive Lean 4 Universal redundant-manipulator rank-nullity count proving `dof_task < dof_arm` implies a nontrivial null-space `dof_arm - dof_task >= 1` with exact sum `dof_task + (dof_arm - dof_task) = dof_arm`

- **Original Paper:** Liyou Zhou, Omar Faris, Sebastian Pattinson, Fulvio Forni, [arXiv:2612.03667](https://arxiv.org/abs/2612.03667)
- **Date (UTC):** 2026-12-04T02:34:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70ba7c27880b2c94`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_warmt_nullspace_dof.py`](src/verify_warmt_nullspace_dof.py), [`lean/WarmtNullspaceDof.lean`](lean/WarmtNullspaceDof.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liyou Zhou, Omar Faris, Sebastian Pattinson, Fulvio Forni ([arXiv:2612.03667](https://arxiv.org/abs/2612.03667), *WARM-T: A Whole Arm Teleoperation Framework for Dexterous Manipulation and Robot Learning*) study WARM-T: A Whole Arm Teleoperation Framework for Dexterous Manipulation and Robot Learning.

## Our Verified Contribution

1. **Universal redundant-manipulator rank-nullity count proving `dof_task < dof_arm` implies a nontrivial null-space `dof_arm - dof_task >= 1` with exact sum `dof_task + (dof_arm - dof_task) = dof_arm` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WARM-T Redundant Arm Null-Space Degree-of-Freedom Conservation) (Python `0/0/0`, `70ba7c27880b2c94`):** exact-Q/integer verification.
