# Two Paths to Core+: Constructive Lean 4 Universal 3-Player Core-Imputation Surplus Conservation proving individual rationality (`v1 <= x1`, `v2 <= x2`, `v3 <= x3`) and grand-coalition efficiency (`x1 + x2 + x3 = vAll`) force `v1 + v2 + v3 <= vAll` with exact surplus partition `(x1 - v1) + (x2 - v2) + (x3 - v3) = vAll - (v1 + v2 + v3)`

- **Original Paper:** Matthew M. Casey, [arXiv:2612.06283](https://arxiv.org/abs/2612.06283)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9d1f02077ba3845`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_two_paths_core.py`](src/verify_two_paths_core.py), [`lean/TwoPathsCore.lean`](lean/TwoPathsCore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew M. Casey ([arXiv:2612.06283](https://arxiv.org/abs/2612.06283), *Two Paths to Core+*) study Two Paths to Core+.

## Our Verified Contribution

1. **Universal 3-Player Core-Imputation Surplus Conservation proving individual rationality (`v1 <= x1`, `v2 <= x2`, `v3 <= x3`) and grand-coalition efficiency (`x1 + x2 + x3 = vAll`) force `v1 + v2 + v3 <= vAll` with exact surplus partition `(x1 - v1) + (x2 - v2) + (x3 - v3) = vAll - (v1 + v2 + v3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cooperative-Game Core+ Individual-Rationality Super-Additivity Necessity) (Python `0/0/0`, `a9d1f02077ba3845`):** exact-Q/integer verification.
