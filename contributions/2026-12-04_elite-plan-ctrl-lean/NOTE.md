# What do elite plans tell us? Matched controls for visual world-model planning: Constructive Lean 4 Universal matched-control lift proving whenever elite world-model plans strictly beat matched controls (`rCtrl < rElite`), verified planning lift `rElite - rCtrl` is strictly positive (`1 <= rElite - rCtrl` and `rCtrl + (rElite - rCtrl) = rElite`)

- **Original Paper:** Alexandre Cassimiro Andreani, [arXiv:2612.00814](https://arxiv.org/abs/2612.00814)
- **Date (UTC):** 2026-12-04T12:05:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`18b54ba102b96326`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_elite_plan_ctrl.py`](src/verify_elite_plan_ctrl.py), [`lean/ElitePlanCtrl.lean`](lean/ElitePlanCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexandre Cassimiro Andreani ([arXiv:2612.00814](https://arxiv.org/abs/2612.00814), *What do elite plans tell us? Matched controls for visual world-model planning*) study What do elite plans tell us? Matched controls for visual world-model planning.

## Our Verified Contribution

1. **Universal matched-control lift proving whenever elite world-model plans strictly beat matched controls (`rCtrl < rElite`), verified planning lift `rElite - rCtrl` is strictly positive (`1 <= rElite - rCtrl` and `rCtrl + (rElite - rCtrl) = rElite`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Visual World-Model Elite-Plan vs Matched-Control Lift Bound) (Python `0/0/0`, `18b54ba102b96326`):** exact-Q/integer verification.
