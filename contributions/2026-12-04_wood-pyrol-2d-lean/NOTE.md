# Two-dimensional modeling of coupled drying and oxidative pyrolysis of wood cylinders under convective-radiative heating: Constructive Lean 4 Universal Pyrolysis-Drying Mass Conservation proving total wet wood mass `tot = char + vol + moist` with moisture content `1 <= moist` satisfies `char + vol < tot` and `tot - (char + vol) = moist`.

- **Original Paper:** Anurag Bhattacharjee, Jorge Valdivia, James L. Urban, [arXiv:2611.38470](https://arxiv.org/abs/2611.38470)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fb9202a2878159c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wood_pyrol_2d.py`](src/verify_wood_pyrol_2d.py), [`lean/WoodPyrol2d.lean`](lean/WoodPyrol2d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anurag Bhattacharjee, Jorge Valdivia, James L. Urban ([arXiv:2611.38470](https://arxiv.org/abs/2611.38470), *Two-dimensional modeling of coupled drying and oxidative pyrolysis of wood cylinders under convective-radiative heating*) study Two-dimensional modeling of coupled drying and oxidative pyrolysis of wood cylinders under convective-radiative heating.

## Our Verified Contribution

1. **Universal Pyrolysis-Drying Mass Conservation proving total wet wood mass `tot = char + vol + moist` with moisture content `1 <= moist` satisfies `char + vol < tot` and `tot - (char + vol) = moist`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wood-Cylinder Coupled Drying & Oxidative-Pyrolysis Mass-Balance Identity) (Python `0/0/0`, `7fb9202a2878159c`):** exact-Q/integer verification.
