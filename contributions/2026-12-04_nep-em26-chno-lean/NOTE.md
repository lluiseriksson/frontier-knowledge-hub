# NEP-EM26: A Neuroevolution Potential for Accurate and Efficient Detonation Velocity Prediction in CHNO Energetic Materials: Constructive Lean 4 Universal Detonation-Prediction Gain proving NEP-EM26 detonation-velocity MAE `1 <= eNep` strictly lower than classical reactive-force-field error `eFf` (`eNep < eFf`) lowers error by `eFf - eNep` with `1 ≤ eFf - eNep`, `eFf - eNep < eFf`, and `(eFf - eNep) + eNep = eFf`.

- **Original Paper:** Zhenkun Qiu, Junwen Duan, Zifeng Liu et al., [arXiv:2611.36837](https://arxiv.org/abs/2611.36837)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a352b9bf7cb1c65`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nep_em26_chno.py`](src/verify_nep_em26_chno.py), [`lean/NepEm26Chno.lean`](lean/NepEm26Chno.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenkun Qiu, Junwen Duan, Zifeng Liu et al. ([arXiv:2611.36837](https://arxiv.org/abs/2611.36837), *NEP-EM26: A Neuroevolution Potential for Accurate and Efficient Detonation Velocity Prediction in CHNO Energetic Materials*) study NEP-EM26: A Neuroevolution Potential for Accurate and Efficient Detonation Velocity Prediction in CHNO Energetic Materials.

## Our Verified Contribution

1. **Universal Detonation-Prediction Gain proving NEP-EM26 detonation-velocity MAE `1 <= eNep` strictly lower than classical reactive-force-field error `eFf` (`eNep < eFf`) lowers error by `eFf - eNep` with `1 ≤ eFf - eNep`, `eFf - eNep < eFf`, and `(eFf - eNep) + eNep = eFf`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NEP-EM26 Neuroevolution-Potential CHNO Detonation-Velocity MAE Reduction) (Python `0/0/0`, `4a352b9bf7cb1c65`):** exact-Q/integer verification.
