# Comment on "In search of the electron-phonon contribution to total energy": Constructive Lean 4 Universal Total-Energy Split proving crystal total-energy scale `eTot` decomposed into static Born-Oppenheimer energy `eBo` and non-adiabatic electron-phonon correction `1 <= eEp` (`eBo + eEp = eTot`) satisfies `eBo < eTot` and `eTot - eBo = eEp`.

- **Original Paper:** Shilpa Paul, Amrita Bhattacharya, T. R. S. Prasanna, [arXiv:2611.35050](https://arxiv.org/abs/2611.35050)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c45080fa08a347cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eph_tot_en_cmt.py`](src/verify_eph_tot_en_cmt.py), [`lean/EphTotEnCmt.lean`](lean/EphTotEnCmt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shilpa Paul, Amrita Bhattacharya, T. R. S. Prasanna ([arXiv:2611.35050](https://arxiv.org/abs/2611.35050), *Comment on "In search of the electron-phonon contribution to total energy"*) study Comment on "In search of the electron-phonon contribution to total energy".

## Our Verified Contribution

1. **Universal Total-Energy Split proving crystal total-energy scale `eTot` decomposed into static Born-Oppenheimer energy `eBo` and non-adiabatic electron-phonon correction `1 <= eEp` (`eBo + eEp = eTot`) satisfies `eBo < eTot` and `eTot - eBo = eEp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Crystal Total-Energy Born-Oppenheimer vs Electron-Phonon Partition Identity) (Python `0/0/0`, `c45080fa08a347cf`):** exact-Q/integer verification.
