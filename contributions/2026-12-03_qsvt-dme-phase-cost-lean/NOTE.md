# Nonlinear amplitude transformations on unknown quantum states: the standard QSVT phase factors are the most expensive: Constructive Lean 4 Universal Quadratic DME Sample-Complexity Scaling (Factor k Shrink -> k^2 >= 4x Copy Savings)

- **Original Paper:** Jens Renders, Cedric Damour, Frederic Cadet, Jingbo Wang, [arXiv:2612.03372](https://arxiv.org/abs/2612.03372)
- **Date (UTC):** 2026-12-03T21:00:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62bb83ccebf24481`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qsvt_dme_phase_cost.py`](src/verify_qsvt_dme_phase_cost.py), [`lean/QsvtDmePhaseCost.lean`](lean/QsvtDmePhaseCost.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jens Renders, Cedric Damour, Frederic Cadet, Jingbo Wang ([arXiv:2612.03372](https://arxiv.org/abs/2612.03372), *Nonlinear amplitude transformations on unknown quantum states: the standard QSVT phase factors are the most expensive*) show Density Matrix Exponentiation sample complexity scales quadratically with QSVT phase-factor magnitudes, making standard phase factors most costly.

## Our Verified Contribution

1. **Universal Quadratic DME Sample-Complexity Scaling (Factor k Shrink -> k^2 >= 4x Copy Savings) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Quadratic Phase-Norm & Cauchy-Schwarz Audit (Python `0/0/0`, `62bb83ccebf24481`):** exact-Q/integer verification.
