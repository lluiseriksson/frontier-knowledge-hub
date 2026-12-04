# Towards Adaptive Whole-Body Control for Humanoid Loco-Manipulation of Coupled Loads: Constructive Lean 4 Universal Coupled-Load Mass Monotonicity proving carrying positive payload `mLoad >= 1` strictly increases total system inertia `mRobot < mRobot + mLoad`

- **Original Paper:** Sri Aditya Deevi, Guillem Casadesus Vila, Grace X. Gao, [arXiv:2612.00188](https://arxiv.org/abs/2612.00188)
- **Date (UTC):** 2026-12-04T12:06:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5462804f63d6e15`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_humanoid_locoman.py`](src/verify_humanoid_locoman.py), [`lean/HumanoidLocoman.lean`](lean/HumanoidLocoman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sri Aditya Deevi, Guillem Casadesus Vila, Grace X. Gao ([arXiv:2612.00188](https://arxiv.org/abs/2612.00188), *Towards Adaptive Whole-Body Control for Humanoid Loco-Manipulation of Coupled Loads*) study Towards Adaptive Whole-Body Control for Humanoid Loco-Manipulation of Coupled Loads.

## Our Verified Contribution

1. **Universal Coupled-Load Mass Monotonicity proving carrying positive payload `mLoad >= 1` strictly increases total system inertia `mRobot < mRobot + mLoad` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Humanoid Loco-Manipulation Coupled-Load Mass Conservation) (Python `0/0/0`, `e5462804f63d6e15`):** exact-Q/integer verification.
