# Sweep #7332 — Non-adiabatic electron-ion dynamics in anharmonic Moire structures: Constructive Lean 4 Universal Born-Oppenheimer Breakdown Split proving total electron-phonon self-energy scale `eTot` decomposed into adiabatic Born-Oppenheimer term `eAd` and anharmonic non-adiabatic correction `1 <= eNad` (`eAd + eNad = eTot`) satisfies `eAd < eTot` and `eTot - eAd = eNad`. (`arXiv:2611.37294`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Shaswati Mandal, Piotr Chudzinski ([arXiv:2611.37294](https://arxiv.org/abs/2611.37294))
- **Contribution:** `contributions/2026-12-04_moire-nonadiab-lean` (#7070)
- **Verification:** Python `0/0/0` (`a578ec9091372df2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Born-Oppenheimer Breakdown Split proving total electron-phonon self-energy scale `eTot` decomposed into adiabatic Born-Oppenheimer term `eAd` and anharmonic non-adiabatic correction `1 <= eNad` (`eAd + eNad = eTot`) satisfies `eAd < eTot` and `eTot - eAd = eNad`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Anharmonic Moire-Superlattice Adiabatic-vs-Non-Adiabatic Electron-Ion Coupling Split) (`0/0/0`):** exact arithmetic audit (`a578ec9091372df2`).
