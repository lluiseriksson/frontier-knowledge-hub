# An Efficient Autonomous Exploration Method based on Frontier and Space Division for Quadrotors: Constructive Lean 4 Universal 3D Map-Volume Conservation proving clearing `1 <= step <= unk` unknown voxels strictly enlarges explored volume `exp < exp + step` while preserving exact map partition `(exp + step) + fr + (unk - step) = exp + fr + unk`

- **Original Paper:** Zhaoqi Wang, Haoxiang Chen, Jinting Liu, Kang Hu, [arXiv:2612.06079](https://arxiv.org/abs/2612.06079)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fc1b8368ccb1c275`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quad_front_div.py`](src/verify_quad_front_div.py), [`lean/QuadFrontDiv.lean`](lean/QuadFrontDiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaoqi Wang, Haoxiang Chen, Jinting Liu, Kang Hu ([arXiv:2612.06079](https://arxiv.org/abs/2612.06079), *An Efficient Autonomous Exploration Method based on Frontier and Space Division for Quadrotors*) study An Efficient Autonomous Exploration Method based on Frontier and Space Division for Quadrotors.

## Our Verified Contribution

1. **Universal 3D Map-Volume Conservation proving clearing `1 <= step <= unk` unknown voxels strictly enlarges explored volume `exp < exp + step` while preserving exact map partition `(exp + step) + fr + (unk - step) = exp + fr + unk` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quadrotor Frontier Space-Division Map-Volume Exploration Conservation) (Python `0/0/0`, `fc1b8368ccb1c275`):** exact-Q/integer verification.
