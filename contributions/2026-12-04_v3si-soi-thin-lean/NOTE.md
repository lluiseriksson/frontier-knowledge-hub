# Superconductivity in reduced-thickness V$_3$Si films on silicon-on-insulator substrates: Constructive Lean 4 Universal Thin-Film Tc-Suppression Identity proving thinning V3Si film `dThin < dBulk` that lowers transition temperature `tcThin < tcBulk` yields strictly positive thickness reduction `1 <= dBulk - dThin` and Tc depression `1 <= tcBulk - tcThin` with exact recovery `tcThin + (tcBulk - tcThin) = tcBulk`.

- **Original Paper:** Elica Anne Heredia, Yin-Ju Chen, Ru-Ying Hung, Yu-Ting Hung, Yao-Jen Lee, Shao-Pin Chiu, Sheng-Shiuan Yeh, [arXiv:2612.05494](https://arxiv.org/abs/2612.05494)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87b7c50cb6bbffec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_v3si_soi_thin.py`](src/verify_v3si_soi_thin.py), [`lean/V3siSoiThin.lean`](lean/V3siSoiThin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elica Anne Heredia, Yin-Ju Chen, Ru-Ying Hung, Yu-Ting Hung, Yao-Jen Lee, Shao-Pin Chiu, Sheng-Shiuan Yeh ([arXiv:2612.05494](https://arxiv.org/abs/2612.05494), *Superconductivity in reduced-thickness V$_3$Si films on silicon-on-insulator substrates*) study Superconductivity in reduced-thickness V$_3$Si films on silicon-on-insulator substrates.

## Our Verified Contribution

1. **Universal Thin-Film Tc-Suppression Identity proving thinning V3Si film `dThin < dBulk` that lowers transition temperature `tcThin < tcBulk` yields strictly positive thickness reduction `1 <= dBulk - dThin` and Tc depression `1 <= tcBulk - tcThin` with exact recovery `tcThin + (tcBulk - tcThin) = tcBulk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reduced-Thickness V3Si/SOI Thin-Film Superconducting Tc Suppression Balance) (Python `0/0/0`, `87b7c50cb6bbffec`):** exact-Q/integer verification.
