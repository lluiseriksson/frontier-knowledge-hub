# Deep Learning and Conformal Prediction for Uncertainty-Aware Solar Irradiance Forecasting in Rural Microgrids in Limpopo Province: Constructive Lean 4 Universal Conformal Band Width Identity proving a split-conformal irradiance forecast `yHat` with half-width `1 <= qConf < yHat` spans `(yHat + qConf) - (yHat - qConf) = 2 * qConf` with exact midpoint sum `(yHat - qConf) + (yHat + qConf) = 2 * yHat`.

- **Original Paper:** Ntanganedzeni Mandiwana, Caston Sigauke, Thakhani Ravele, Jean Claude Ndogmo, [arXiv:2612.04611](https://arxiv.org/abs/2612.04611)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d74f280ebe9f571e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_solar_conf_grid.py`](src/verify_solar_conf_grid.py), [`lean/SolarConfGrid.lean`](lean/SolarConfGrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ntanganedzeni Mandiwana, Caston Sigauke, Thakhani Ravele, Jean Claude Ndogmo ([arXiv:2612.04611](https://arxiv.org/abs/2612.04611), *Deep Learning and Conformal Prediction for Uncertainty-Aware Solar Irradiance Forecasting in Rural Microgrids in Limpopo Province*) study Deep Learning and Conformal Prediction for Uncertainty-Aware Solar Irradiance Forecasting in Rural Microgrids in Limpopo Province.

## Our Verified Contribution

1. **Universal Conformal Band Width Identity proving a split-conformal irradiance forecast `yHat` with half-width `1 <= qConf < yHat` spans `(yHat + qConf) - (yHat - qConf) = 2 * qConf` with exact midpoint sum `(yHat - qConf) + (yHat + qConf) = 2 * yHat`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Split-Conformal Solar-Irradiance Prediction-Interval Symmetry Identity) (Python `0/0/0`, `d74f280ebe9f571e`):** exact-Q/integer verification.
