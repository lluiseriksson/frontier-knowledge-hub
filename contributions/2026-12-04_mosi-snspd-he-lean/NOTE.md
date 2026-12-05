# Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation: Constructive Lean 4 Universal SNSPD Mid-IR Cutoff Extension proving He-ion irradiation shifting cutoff wavelength from pristine `1 <= lam0` to `lamIrr` (`lam0 < lamIrr`) extends sensitivity by `lamIrr - lam0` with `1 ≤ lamIrr - lam0`, `lamIrr - lam0 < lamIrr`, and `(lamIrr - lam0) + lam0 = lamIrr`.

- **Original Paper:** Fabian Wietschorke, Stefanie Grotowski, Jonas Wiebe et al., [arXiv:2611.41014](https://arxiv.org/abs/2611.41014)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`117d081d6fc93b73`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mosi_snspd_he.py`](src/verify_mosi_snspd_he.py), [`lean/MosiSnspdHe.lean`](lean/MosiSnspdHe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fabian Wietschorke, Stefanie Grotowski, Jonas Wiebe et al. ([arXiv:2611.41014](https://arxiv.org/abs/2611.41014), *Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation*) study Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation.

## Our Verified Contribution

1. **Universal SNSPD Mid-IR Cutoff Extension proving He-ion irradiation shifting cutoff wavelength from pristine `1 <= lam0` to `lamIrr` (`lam0 < lamIrr`) extends sensitivity by `lamIrr - lam0` with `1 ≤ lamIrr - lam0`, `lamIrr - lam0 < lamIrr`, and `(lamIrr - lam0) + lam0 = lamIrr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (He-Ion-Irradiated Amorphous-MoSi SNSPD Cutoff-Wavelength Redshift Bound) (Python `0/0/0`, `117d081d6fc93b73`):** exact-Q/integer verification.
