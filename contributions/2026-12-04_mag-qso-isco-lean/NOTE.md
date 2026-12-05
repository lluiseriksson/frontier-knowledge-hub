# Zooming Out From Magnetically-Dominated Quasar Disks: Radiation and Outflows From ISCO to Parsec Scales: Constructive Lean 4 Universal Parsec-to-ISCO Mass Flux Balance proving parsec-scale inflow `mIn = mBh + mWind` split between horizon accretion `mBh` and magnetically launched wind `1 <= mWind` satisfies `mBh < mIn` and `mIn - mBh = mWind`.

- **Original Paper:** Philip F. Hopkins, Jaeden Bardati, Hyerin Cho et al., [arXiv:2611.38339](https://arxiv.org/abs/2611.38339)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d66fed5ee1c0497b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mag_qso_isco.py`](src/verify_mag_qso_isco.py), [`lean/MagQsoIsco.lean`](lean/MagQsoIsco.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philip F. Hopkins, Jaeden Bardati, Hyerin Cho et al. ([arXiv:2611.38339](https://arxiv.org/abs/2611.38339), *Zooming Out From Magnetically-Dominated Quasar Disks: Radiation and Outflows From ISCO to Parsec Scales*) study Zooming Out From Magnetically-Dominated Quasar Disks: Radiation and Outflows From ISCO to Parsec Scales.

## Our Verified Contribution

1. **Universal Parsec-to-ISCO Mass Flux Balance proving parsec-scale inflow `mIn = mBh + mWind` split between horizon accretion `mBh` and magnetically launched wind `1 <= mWind` satisfies `mBh < mIn` and `mIn - mBh = mWind`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Magnetically-Dominated Quasar-Disk Accretion vs Outflow Mass-Flux Conservation) (Python `0/0/0`, `d66fed5ee1c0497b`):** exact-Q/integer verification.
