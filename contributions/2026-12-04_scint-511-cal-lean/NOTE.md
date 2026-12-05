# A method for energy calibration of scintillation detectors using 511 keV photons produced in cosmic-ray-induced air showers: Constructive Lean 4 Universal Two-Photon Annihilation Energy Conservation proving equal back-to-back annihilation photons of energy `eAnn` (`1 <= eAnn`) sum to total pair rest energy `eAnn + eAnn = 2 * eAnn` with even total `(2 * eAnn) % 2 = 0` (`511 + 511 = 1022 keV`).

- **Original Paper:** M. Aoyagi, M. Ohnishi, K.Hibino, N. Hotta, D. Ikeda, Y. Katayose, K. Kawata, Y. Noguchi, A. Shiomi, Y. Tameda, S. Udo, K. Yamazaki, M. Takita, [arXiv:2612.04989](https://arxiv.org/abs/2612.04989)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0d54bb5f7bf60f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scint_511_cal.py`](src/verify_scint_511_cal.py), [`lean/Scint511Cal.lean`](lean/Scint511Cal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Aoyagi, M. Ohnishi, K.Hibino, N. Hotta, D. Ikeda, Y. Katayose, K. Kawata, Y. Noguchi, A. Shiomi, Y. Tameda, S. Udo, K. Yamazaki, M. Takita ([arXiv:2612.04989](https://arxiv.org/abs/2612.04989), *A method for energy calibration of scintillation detectors using 511 keV photons produced in cosmic-ray-induced air showers*) study A method for energy calibration of scintillation detectors using 511 keV photons produced in cosmic-ray-induced air showers.

## Our Verified Contribution

1. **Universal Two-Photon Annihilation Energy Conservation proving equal back-to-back annihilation photons of energy `eAnn` (`1 <= eAnn`) sum to total pair rest energy `eAnn + eAnn = 2 * eAnn` with even total `(2 * eAnn) % 2 = 0` (`511 + 511 = 1022 keV`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron-Positron 511 keV Annihilation Calibration Pair-Energy Identity) (Python `0/0/0`, `a0d54bb5f7bf60f3`):** exact-Q/integer verification.
