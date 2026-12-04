# Testing nodal disk precession with eclipse timings and profile variability in OGLE-BLG-ECL-275974: Constructive Lean 4 Universal signed `O - C` eclipse-timing identity proving `tCalc + (tObs - tCalc) = tObs` and sign reversal `-(tObs - tCalc) = tCalc - tObs` on `Int`

- **Original Paper:** Ronald Mennickent, Gojko Djurašević, Jelena Petrović, Igor Soszy{ń}ski, [arXiv:2612.00341](https://arxiv.org/abs/2612.00341)
- **Date (UTC):** 2026-12-04T07:17:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7047ea50f9a2c0b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ogle_nodal_precess.py`](src/verify_ogle_nodal_precess.py), [`lean/OgleNodalPrecess.lean`](lean/OgleNodalPrecess.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ronald Mennickent, Gojko Djurašević, Jelena Petrović, Igor Soszy{ń}ski ([arXiv:2612.00341](https://arxiv.org/abs/2612.00341), *Testing nodal disk precession with eclipse timings and profile variability in OGLE-BLG-ECL-275974*) study Testing nodal disk precession with eclipse timings and profile variability in OGLE-BLG-ECL-275974.

## Our Verified Contribution

1. **Universal signed `O - C` eclipse-timing identity proving `tCalc + (tObs - tCalc) = tObs` and sign reversal `-(tObs - tCalc) = tCalc - tObs` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OGLE-BLG-ECL-275974 Nodal-Precession Eclipse O-C Timing Recovery) (Python `0/0/0`, `7047ea50f9a2c0b3`):** exact-Q/integer verification.
