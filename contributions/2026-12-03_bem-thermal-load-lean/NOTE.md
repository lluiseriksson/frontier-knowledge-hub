# Progress Report: Comparing Building Energy Modeling Approaches from Real-World Laboratory Buildings: Constructive Lean 4 Universal steady-state building heating-load theorem (`Q = U * (Tin - Tout)`, `U > 0`, `To2 < To1 < Tin`)

- **Original Paper:** Haozhen Cheng, Kevin Waiz, Felix Langner, Erfan Tajalli-Ardekani, Karl-Heinz Häfele, Andreas Geiger, [arXiv:2612.03510](https://arxiv.org/abs/2612.03510)
- **Date (UTC):** 2026-12-03T22:41:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c867e37dfaeb7e35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bem_thermal_load.py`](src/verify_bem_thermal_load.py), [`lean/BemThermalLoad.lean`](lean/BemThermalLoad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haozhen Cheng, Kevin Waiz, Felix Langner, Erfan Tajalli-Ardekani, Karl-Heinz Häfele, Andreas Geiger ([arXiv:2612.03510](https://arxiv.org/abs/2612.03510), *Progress Report: Comparing Building Energy Modeling Approaches from Real-World Laboratory Buildings*) study Progress Report: Comparing Building Energy Modeling Approaches from Real-World Laboratory Buildings.

## Our Verified Contribution

1. **Universal steady-state building heating-load theorem (`Q = U * (Tin - Tout)`, `U > 0`, `To2 < To1 < Tin`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Living-Lab Building Energy Modeling (`BEM`): Envelope Heating-Demand Law) (Python `0/0/0`, `c867e37dfaeb7e35`):** exact-Q/integer verification.
