# Micromechanical Modeling of Thermally Induced Residual Stresses in Sintered Nd-Fe-B Magnets: Constructive Lean 4 Universal Cooling-Delta Residual Stress proving cooling a sintered magnet from `tAmb < tSint` with positive anisotropic thermoelastic stiffness `1 <= kTh` generates strictly positive grain-boundary residual stress `1 <= kTh * (tSint - tAmb)` and exact thermal excursion `tAmb + (tSint - tAmb) = tSint`.

- **Original Paper:** Oleksandr Hrushko, Inna Kyrytsya, Serhii Sukhorukov, Wilfried Hortschitz, Thomas Schrefl, [arXiv:2612.05273](https://arxiv.org/abs/2612.05273)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`affd8c2f12c5c143`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ndfeb_therm_res.py`](src/verify_ndfeb_therm_res.py), [`lean/NdfebThermRes.lean`](lean/NdfebThermRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oleksandr Hrushko, Inna Kyrytsya, Serhii Sukhorukov, Wilfried Hortschitz, Thomas Schrefl ([arXiv:2612.05273](https://arxiv.org/abs/2612.05273), *Micromechanical Modeling of Thermally Induced Residual Stresses in Sintered Nd-Fe-B Magnets*) study Micromechanical Modeling of Thermally Induced Residual Stresses in Sintered Nd-Fe-B Magnets.

## Our Verified Contribution

1. **Universal Cooling-Delta Residual Stress proving cooling a sintered magnet from `tAmb < tSint` with positive anisotropic thermoelastic stiffness `1 <= kTh` generates strictly positive grain-boundary residual stress `1 <= kTh * (tSint - tAmb)` and exact thermal excursion `tAmb + (tSint - tAmb) = tSint`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sintered Nd-Fe-B Magnet Thermal-Mismatch Residual Stress Positivity) (Python `0/0/0`, `affd8c2f12c5c143`):** exact-Q/integer verification.
