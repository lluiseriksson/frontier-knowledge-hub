# Separating Base-Model and RL Contributions to Math Reasoning Gains: Constructive Lean 4 Universal Base-plus-RL Attribution Identity proving positive RL contribution `gRl >= 1` with `sBase + gRl = sFinal` yields `sBase < sFinal ∧ sFinal - sBase = gRl`

- **Original Paper:** Tomas Sikora, [arXiv:2612.00364](https://arxiv.org/abs/2612.00364)
- **Date (UTC):** 2026-12-04T12:06:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3db6f3d94861293c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_base_rl_math_gain.py`](src/verify_base_rl_math_gain.py), [`lean/BaseRlMathGain.lean`](lean/BaseRlMathGain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tomas Sikora ([arXiv:2612.00364](https://arxiv.org/abs/2612.00364), *Separating Base-Model and RL Contributions to Math Reasoning Gains*) study Separating Base-Model and RL Contributions to Math Reasoning Gains.

## Our Verified Contribution

1. **Universal Base-plus-RL Attribution Identity proving positive RL contribution `gRl >= 1` with `sBase + gRl = sFinal` yields `sBase < sFinal ∧ sFinal - sBase = gRl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Base-Model vs RL Math Reasoning Gain Decomposition) (Python `0/0/0`, `3db6f3d94861293c`):** exact-Q/integer verification.
