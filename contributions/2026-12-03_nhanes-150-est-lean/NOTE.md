# Language models as blind estimators of real-world health data: Constructive Lean 4 Universal uncertainty-calibration criterion proving under `nCal + nMiscal = Q`, miscalibrated health estimates vanish (`nMiscal = 0`) IFF all `Q` blind NHANES estimates are well-calibrated (`nCal = Q`)

- **Original Paper:** Kevin Perez, [arXiv:2612.02538](https://arxiv.org/abs/2612.02538)
- **Date (UTC):** 2026-12-04T04:51:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`281f61ff182e3900`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nhanes_150_est.py`](src/verify_nhanes_150_est.py), [`lean/Nhanes150Est.lean`](lean/Nhanes150Est.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kevin Perez ([arXiv:2612.02538](https://arxiv.org/abs/2612.02538), *Language models as blind estimators of real-world health data*) study Language models as blind estimators of real-world health data.

## Our Verified Contribution

1. **Universal uncertainty-calibration criterion proving under `nCal + nMiscal = Q`, miscalibrated health estimates vanish (`nMiscal = 0`) IFF all `Q` blind NHANES estimates are well-calibrated (`nCal = Q`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NHANES Quantitative Health Blind-Estimation Calibration Equivalence) (Python `0/0/0`, `281f61ff182e3900`):** exact-Q/integer verification.
