# Piezoelectric energy harvesting from ambient vibrations: Constructive Lean 4 Universal Piezoelectric Power Conservation proving mechanical input power `pIn = pElec + pDamp` with mechanical damping `1 <= pDamp` strictly bounds harvested electrical power `pElec < pIn` with `pIn - pElec = pDamp`.

- **Original Paper:** Igor A. Khovanov, [arXiv:2611.41802](https://arxiv.org/abs/2611.41802)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`feabf659ac80c131`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_piezo_vib_harv.py`](src/verify_piezo_vib_harv.py), [`lean/PiezoVibHarv.lean`](lean/PiezoVibHarv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Igor A. Khovanov ([arXiv:2611.41802](https://arxiv.org/abs/2611.41802), *Piezoelectric energy harvesting from ambient vibrations*) study Piezoelectric energy harvesting from ambient vibrations.

## Our Verified Contribution

1. **Universal Piezoelectric Power Conservation proving mechanical input power `pIn = pElec + pDamp` with mechanical damping `1 <= pDamp` strictly bounds harvested electrical power `pElec < pIn` with `pIn - pElec = pDamp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Piezoelectric Ambient-Vibration Energy-Harvesting Power-Balance Bound) (Python `0/0/0`, `feabf659ac80c131`):** exact-Q/integer verification.
