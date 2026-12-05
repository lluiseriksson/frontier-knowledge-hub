# Evolutionary Map of the Universe (EMU): the fraction of radio-detected quasi-stellar objects at high redshift: Constructive Lean 4 Universal High-z Radio-QSO Split proving partitioning `tot` high-redshift quasars into EMU radio-detected sources `1 <= nRad` and radio-quiet/undetected quasars `nQui` (`nRad + nQui = tot`) satisfies `nQui < tot` and `tot - nRad = nQui`.

- **Original Paper:** A. Caccianiga, D. Dallacasa, L. Ighina et al., [arXiv:2611.34149](https://arxiv.org/abs/2611.34149)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0658092d239ffd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_emu_highz_rqso.py`](src/verify_emu_highz_rqso.py), [`lean/EmuHighzRqso.lean`](lean/EmuHighzRqso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Caccianiga, D. Dallacasa, L. Ighina et al. ([arXiv:2611.34149](https://arxiv.org/abs/2611.34149), *Evolutionary Map of the Universe (EMU): the fraction of radio-detected quasi-stellar objects at high redshift*) study Evolutionary Map of the Universe (EMU): the fraction of radio-detected quasi-stellar objects at high redshift.

## Our Verified Contribution

1. **Universal High-z Radio-QSO Split proving partitioning `tot` high-redshift quasars into EMU radio-detected sources `1 <= nRad` and radio-quiet/undetected quasars `nQui` (`nRad + nQui = tot`) satisfies `nQui < tot` and `tot - nRad = nQui`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EMU High-Redshift QSO Radio-Detected vs Radio-Quiet Census Conservation) (Python `0/0/0`, `d0658092d239ffd4`):** exact-Q/integer verification.
