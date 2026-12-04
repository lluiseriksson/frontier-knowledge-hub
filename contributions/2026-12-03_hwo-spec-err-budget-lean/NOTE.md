# Spectroscopic Error-Budget Model for the Habitable Worlds Observatory: Constructive Lean 4 Universal additive error-budget bound proving total extracted-spectrum variance `v_obs + v_cal + v_shot` reaches the photon-shot-noise floor `v_shot` IFF observatory disturbance and calibration variances both vanish (`v_obs = 0 ∧ v_cal = 0`)

- **Original Paper:** Slava G. Turyshev, [arXiv:2612.02525](https://arxiv.org/abs/2612.02525)
- **Date (UTC):** 2026-12-04T04:50:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c491c75cd79a8514`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hwo_spec_err_budget.py`](src/verify_hwo_spec_err_budget.py), [`lean/HwoSpecErrBudget.lean`](lean/HwoSpecErrBudget.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Slava G. Turyshev ([arXiv:2612.02525](https://arxiv.org/abs/2612.02525), *Spectroscopic Error-Budget Model for the Habitable Worlds Observatory*) study Spectroscopic Error-Budget Model for the Habitable Worlds Observatory.

## Our Verified Contribution

1. **Universal additive error-budget bound proving total extracted-spectrum variance `v_obs + v_cal + v_shot` reaches the photon-shot-noise floor `v_shot` IFF observatory disturbance and calibration variances both vanish (`v_obs = 0 ∧ v_cal = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Habitable Worlds Observatory Spectroscopic Variance Error-Budget Floor) (Python `0/0/0`, `c491c75cd79a8514`):** exact-Q/integer verification.
