# Sweep #7175 — Near-Infrared Photometry of SN 2023bee and the Standardization of Type Ia Supernovae: Constructive Lean 4 Universal NIR Standardization Gain proving NIR distance scatter `1 <= sNir` strictly below optical dust-affected scatter `sOpt` (`sNir < sOpt`) reduces dispersion by `sOpt - sNir` with `1 ≤ sOpt - sNir`, `sOpt - sNir < sOpt`, and `(sOpt - sNir) + sNir = sOpt`. (`arXiv:2611.35469`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Masayuki Yamanaka, Takahiro Nagayama ([arXiv:2611.35469](https://arxiv.org/abs/2611.35469))
- **Contribution:** `contributions/2026-12-04_sn23bee-nir-ia-lean` (#6913)
- **Verification:** Python `0/0/0` (`aa4b672e46c44671`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal NIR Standardization Gain proving NIR distance scatter `1 <= sNir` strictly below optical dust-affected scatter `sOpt` (`sNir < sOpt`) reduces dispersion by `sOpt - sNir` with `1 ≤ sOpt - sNir`, `sOpt - sNir < sOpt`, and `(sOpt - sNir) + sNir = sOpt`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Type Ia Supernova SN 2023bee Near-Infrared vs Optical Hubble-Scatter Reduction) (`0/0/0`):** exact arithmetic audit (`aa4b672e46c44671`).
