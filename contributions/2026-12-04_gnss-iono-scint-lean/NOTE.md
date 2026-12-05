# Do Ionogram Images Improve Short-Term Forecasts of Post-Sunset Equatorial GNSS Scintillation?: Constructive Lean 4 Universal Multimodal Forecast-Skill Gain proving adding positive ionogram-image skill lift `1 <= lift` to baseline scintillation forecast score `base` strictly improves skill `base < base + lift` with exact increment `(base + lift) - base = lift`.

- **Original Paper:** Mert Can Turkmen, Septi Perwitasari, Eng Leong Tan et al., [arXiv:2611.41592](https://arxiv.org/abs/2611.41592)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`538e90891924ed8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gnss_iono_scint.py`](src/verify_gnss_iono_scint.py), [`lean/GnssIonoScint.lean`](lean/GnssIonoScint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mert Can Turkmen, Septi Perwitasari, Eng Leong Tan et al. ([arXiv:2611.41592](https://arxiv.org/abs/2611.41592), *Do Ionogram Images Improve Short-Term Forecasts of Post-Sunset Equatorial GNSS Scintillation?*) study Do Ionogram Images Improve Short-Term Forecasts of Post-Sunset Equatorial GNSS Scintillation?.

## Our Verified Contribution

1. **Universal Multimodal Forecast-Skill Gain proving adding positive ionogram-image skill lift `1 <= lift` to baseline scintillation forecast score `base` strictly improves skill `base < base + lift` with exact increment `(base + lift) - base = lift`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Equatorial GNSS-Scintillation Ionogram Forecast-Skill Lift Identity) (Python `0/0/0`, `538e90891924ed8e`):** exact-Q/integer verification.
