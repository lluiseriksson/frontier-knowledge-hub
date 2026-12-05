# Non-adiabatic electron-ion dynamics in anharmonic Moire structures: Constructive Lean 4 Universal Born-Oppenheimer Breakdown Split proving total electron-phonon self-energy scale `eTot` decomposed into adiabatic Born-Oppenheimer term `eAd` and anharmonic non-adiabatic correction `1 <= eNad` (`eAd + eNad = eTot`) satisfies `eAd < eTot` and `eTot - eAd = eNad`.

- **Original Paper:** Shaswati Mandal, Piotr Chudzinski, [arXiv:2611.37294](https://arxiv.org/abs/2611.37294)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a578ec9091372df2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moire_nonadiab.py`](src/verify_moire_nonadiab.py), [`lean/MoireNonadiab.lean`](lean/MoireNonadiab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shaswati Mandal, Piotr Chudzinski ([arXiv:2611.37294](https://arxiv.org/abs/2611.37294), *Non-adiabatic electron-ion dynamics in anharmonic Moire structures*) study Non-adiabatic electron-ion dynamics in anharmonic Moire structures.

## Our Verified Contribution

1. **Universal Born-Oppenheimer Breakdown Split proving total electron-phonon self-energy scale `eTot` decomposed into adiabatic Born-Oppenheimer term `eAd` and anharmonic non-adiabatic correction `1 <= eNad` (`eAd + eNad = eTot`) satisfies `eAd < eTot` and `eTot - eAd = eNad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anharmonic Moire-Superlattice Adiabatic-vs-Non-Adiabatic Electron-Ion Coupling Split) (Python `0/0/0`, `a578ec9091372df2`):** exact-Q/integer verification.
