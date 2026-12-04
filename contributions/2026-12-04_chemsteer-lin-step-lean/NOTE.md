# ChemSteer: Controllable Molecular Generation via Locally Linear Steering in Chemical Language Models: Constructive Lean 4 Universal Locally Linear Steering Monotonicity proving positive step `alpha >= 1` and positive gradient gain `gain >= 1` guarantee strict property increase `y0 < y0 + alpha * gain`

- **Original Paper:** Sathvika Anand, Callie Sardina, Ambuj Singh, [arXiv:2612.00454](https://arxiv.org/abs/2612.00454)
- **Date (UTC):** 2026-12-04T12:06:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80311b8712f6ef34`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chemsteer_lin_step.py`](src/verify_chemsteer_lin_step.py), [`lean/ChemsteerLinStep.lean`](lean/ChemsteerLinStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sathvika Anand, Callie Sardina, Ambuj Singh ([arXiv:2612.00454](https://arxiv.org/abs/2612.00454), *ChemSteer: Controllable Molecular Generation via Locally Linear Steering in Chemical Language Models*) study ChemSteer: Controllable Molecular Generation via Locally Linear Steering in Chemical Language Models.

## Our Verified Contribution

1. **Universal Locally Linear Steering Monotonicity proving positive step `alpha >= 1` and positive gradient gain `gain >= 1` guarantee strict property increase `y0 < y0 + alpha * gain` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ChemSteer Locally Linear Molecular Property Steering Bound) (Python `0/0/0`, `80311b8712f6ef34`):** exact-Q/integer verification.
