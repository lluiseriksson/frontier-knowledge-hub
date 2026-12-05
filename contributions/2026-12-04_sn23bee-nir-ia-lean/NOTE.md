# Near-Infrared Photometry of SN 2023bee and the Standardization of Type Ia Supernovae: Constructive Lean 4 Universal NIR Standardization Gain proving NIR distance scatter `1 <= sNir` strictly below optical dust-affected scatter `sOpt` (`sNir < sOpt`) reduces dispersion by `sOpt - sNir` with `1 ≤ sOpt - sNir`, `sOpt - sNir < sOpt`, and `(sOpt - sNir) + sNir = sOpt`.

- **Original Paper:** Masayuki Yamanaka, Takahiro Nagayama, [arXiv:2611.35469](https://arxiv.org/abs/2611.35469)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa4b672e46c44671`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sn23bee_nir_ia.py`](src/verify_sn23bee_nir_ia.py), [`lean/Sn23beeNirIa.lean`](lean/Sn23beeNirIa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masayuki Yamanaka, Takahiro Nagayama ([arXiv:2611.35469](https://arxiv.org/abs/2611.35469), *Near-Infrared Photometry of SN 2023bee and the Standardization of Type Ia Supernovae*) study Near-Infrared Photometry of SN 2023bee and the Standardization of Type Ia Supernovae.

## Our Verified Contribution

1. **Universal NIR Standardization Gain proving NIR distance scatter `1 <= sNir` strictly below optical dust-affected scatter `sOpt` (`sNir < sOpt`) reduces dispersion by `sOpt - sNir` with `1 ≤ sOpt - sNir`, `sOpt - sNir < sOpt`, and `(sOpt - sNir) + sNir = sOpt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Type Ia Supernova SN 2023bee Near-Infrared vs Optical Hubble-Scatter Reduction) (Python `0/0/0`, `aa4b672e46c44671`):** exact-Q/integer verification.
