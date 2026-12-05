# A generalized ghost cell boundary model for incompressible SPH: Constructive Lean 4 Universal ISPH Fluid-Ghost Particle Conservation proving augmenting `fluid` interior particles with `1 <= ghost` boundary ghost particles (`fluid + ghost = tot`) yields `fluid < tot` and `tot - fluid = ghost`.

- **Original Paper:** Hiroyuki Omura, Takayuki Tsunemi, Shunhua Chen et al., [arXiv:2611.41376](https://arxiv.org/abs/2611.41376)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46fefbe932d2becc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ghost_cell_isph.py`](src/verify_ghost_cell_isph.py), [`lean/GhostCellIsph.lean`](lean/GhostCellIsph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroyuki Omura, Takayuki Tsunemi, Shunhua Chen et al. ([arXiv:2611.41376](https://arxiv.org/abs/2611.41376), *A generalized ghost cell boundary model for incompressible SPH*) study A generalized ghost cell boundary model for incompressible SPH.

## Our Verified Contribution

1. **Universal ISPH Fluid-Ghost Particle Conservation proving augmenting `fluid` interior particles with `1 <= ghost` boundary ghost particles (`fluid + ghost = tot`) yields `fluid < tot` and `tot - fluid = ghost`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generalized Ghost-Cell Incompressible-SPH Particle-Budget Conservation) (Python `0/0/0`, `46fefbe932d2becc`):** exact-Q/integer verification.
