# OpenWD: An open-source code for white dwarf atmospheres and model spectra: Constructive Lean 4 Universal atmosphere-grid cardinality monotonicity proving refining effective-temperature grid nodes (`nT1 < nT2`) at positive surface-gravity depth `1 <= nG` strictly expands total synthetic-spectrum grid size (`nT1 * nG < nT2 * nG`)

- **Original Paper:** Kareem El-Badry, Cheyanne Shariat, Geoffrey Mo, Lisa Blomberg, Natsuko Yamaguchi, Joe Smith, [arXiv:2612.00134](https://arxiv.org/abs/2612.00134)
- **Date (UTC):** 2026-12-04T07:17:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10872921cc095b78`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_openwd_atm_grid.py`](src/verify_openwd_atm_grid.py), [`lean/OpenwdAtmGrid.lean`](lean/OpenwdAtmGrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kareem El-Badry, Cheyanne Shariat, Geoffrey Mo, Lisa Blomberg, Natsuko Yamaguchi, Joe Smith ([arXiv:2612.00134](https://arxiv.org/abs/2612.00134), *OpenWD: An open-source code for white dwarf atmospheres and model spectra*) study OpenWD: An open-source code for white dwarf atmospheres and model spectra.

## Our Verified Contribution

1. **Universal atmosphere-grid cardinality monotonicity proving refining effective-temperature grid nodes (`nT1 < nT2`) at positive surface-gravity depth `1 <= nG` strictly expands total synthetic-spectrum grid size (`nT1 * nG < nT2 * nG`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OpenWD White-Dwarf Atmosphere Model-Grid Refinement Scaling) (Python `0/0/0`, `10872921cc095b78`):** exact-Q/integer verification.
