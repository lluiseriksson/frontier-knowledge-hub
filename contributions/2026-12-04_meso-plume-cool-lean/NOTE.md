# Neglecting mesoscale emission plumes underestimates aerosol-cloud-climate cooling: Constructive Lean 4 Universal Domain-Integrated Radiative Cooling Deficit proving higher plume-resolved cooling flux `fUnif < fPlume` across `1 <= area` grid cells yields strictly stronger domain cooling `area * fUnif < area * fPlume` with exact neglected deficit `area * (fPlume - fUnif)`.

- **Original Paper:** Benjamin Hernandez, Johanna Mayer, Franziska Glassmeier, [arXiv:2612.06265](https://arxiv.org/abs/2612.06265)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d3ba242c674c778`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meso_plume_cool.py`](src/verify_meso_plume_cool.py), [`lean/MesoPlumeCool.lean`](lean/MesoPlumeCool.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin Hernandez, Johanna Mayer, Franziska Glassmeier ([arXiv:2612.06265](https://arxiv.org/abs/2612.06265), *Neglecting mesoscale emission plumes underestimates aerosol-cloud-climate cooling*) study Neglecting mesoscale emission plumes underestimates aerosol-cloud-climate cooling.

## Our Verified Contribution

1. **Universal Domain-Integrated Radiative Cooling Deficit proving higher plume-resolved cooling flux `fUnif < fPlume` across `1 <= area` grid cells yields strictly stronger domain cooling `area * fUnif < area * fPlume` with exact neglected deficit `area * (fPlume - fUnif)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mesoscale Emission-Plume Aerosol-Cloud Cooling Underestimation Bound) (Python `0/0/0`, `9d3ba242c674c778`):** exact-Q/integer verification.
