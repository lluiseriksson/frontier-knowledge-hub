# Sweep #7514 — A conservative Runge-Kutta framework for nonlinear free-surface ocean models: Constructive Lean 4 Universal Free-Surface Column Depth proving total water-column depth `hTot` composed of resting bathymetric depth `hRef` plus positive free-surface elevation `1 <= eSurf` (`hRef + eSurf = hTot`) satisfies `hRef < hTot` and `hTot - hRef = eSurf`. (`arXiv:2611.35266`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Simone Silvestri, Jean-Michel Campin, Gregory Wagner et al. ([arXiv:2611.35266](https://arxiv.org/abs/2611.35266))
- **Contribution:** `contributions/2026-12-04_cons-rk-ocean-lean` (#7246)
- **Verification:** Python `0/0/0` (`29f3978231140e05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Free-Surface Column Depth proving total water-column depth `hTot` composed of resting bathymetric depth `hRef` plus positive free-surface elevation `1 <= eSurf` (`hRef + eSurf = hTot`) satisfies `hRef < hTot` and `hTot - hRef = eSurf`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Conservative Runge-Kutta Nonlinear Free-Surface Ocean Column-Depth Conservation) (`0/0/0`):** exact arithmetic audit (`29f3978231140e05`).
