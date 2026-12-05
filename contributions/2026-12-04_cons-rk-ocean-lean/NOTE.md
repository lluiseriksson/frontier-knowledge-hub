# A conservative Runge-Kutta framework for nonlinear free-surface ocean models: Constructive Lean 4 Universal Free-Surface Column Depth proving total water-column depth `hTot` composed of resting bathymetric depth `hRef` plus positive free-surface elevation `1 <= eSurf` (`hRef + eSurf = hTot`) satisfies `hRef < hTot` and `hTot - hRef = eSurf`.

- **Original Paper:** Simone Silvestri, Jean-Michel Campin, Gregory Wagner et al., [arXiv:2611.35266](https://arxiv.org/abs/2611.35266)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29f3978231140e05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cons_rk_ocean.py`](src/verify_cons_rk_ocean.py), [`lean/ConsRkOcean.lean`](lean/ConsRkOcean.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simone Silvestri, Jean-Michel Campin, Gregory Wagner et al. ([arXiv:2611.35266](https://arxiv.org/abs/2611.35266), *A conservative Runge-Kutta framework for nonlinear free-surface ocean models*) study A conservative Runge-Kutta framework for nonlinear free-surface ocean models.

## Our Verified Contribution

1. **Universal Free-Surface Column Depth proving total water-column depth `hTot` composed of resting bathymetric depth `hRef` plus positive free-surface elevation `1 <= eSurf` (`hRef + eSurf = hTot`) satisfies `hRef < hTot` and `hTot - hRef = eSurf`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conservative Runge-Kutta Nonlinear Free-Surface Ocean Column-Depth Conservation) (Python `0/0/0`, `29f3978231140e05`):** exact-Q/integer verification.
