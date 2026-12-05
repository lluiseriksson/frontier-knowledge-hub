# Simulation-based forward modelling of the ACT thermal Sunyaev-Zel'dovich profile around DESI luminous red galaxies: Constructive Lean 4 Universal Stacked-tSZ Profile Decomposition proving stacked Compton-y signal `yTot = y1h + y2h` combining host one-halo pressure `y1h` and correlated two-halo neighbors `1 <= y2h` satisfies `y1h < yTot` and `yTot - y1h = y2h`.

- **Original Paper:** Alicja Brzezowska, Boryana Hadzhiyska, [arXiv:2611.37935](https://arxiv.org/abs/2611.37935)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ba5d584ee1ea42b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_act_tsz_desi.py`](src/verify_act_tsz_desi.py), [`lean/ActTszDesi.lean`](lean/ActTszDesi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alicja Brzezowska, Boryana Hadzhiyska ([arXiv:2611.37935](https://arxiv.org/abs/2611.37935), *Simulation-based forward modelling of the ACT thermal Sunyaev-Zel'dovich profile around DESI luminous red galaxies*) study Simulation-based forward modelling of the ACT thermal Sunyaev-Zel'dovich profile around DESI luminous red galaxies.

## Our Verified Contribution

1. **Universal Stacked-tSZ Profile Decomposition proving stacked Compton-y signal `yTot = y1h + y2h` combining host one-halo pressure `y1h` and correlated two-halo neighbors `1 <= y2h` satisfies `y1h < yTot` and `yTot - y1h = y2h`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ACT-DESI LRG Thermal-SZ One-Halo vs Two-Halo Compton-y Decomposition) (Python `0/0/0`, `6ba5d584ee1ea42b`):** exact-Q/integer verification.
