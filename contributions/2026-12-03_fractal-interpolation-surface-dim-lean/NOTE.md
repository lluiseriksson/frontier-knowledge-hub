# Hausdorff & Minkowski Dimensions of Fractal Interpolation Surfaces: Constructive Lean 4 Universal Bilinear Corner/Midpoint Identities, Dimension Regime N < S < N^2 & Zero-Axiom [] Sharp Massopust Bracket 31/12 < D < 44/17

- **Original Paper:** Robert Małysz, [arXiv:2612.03757](https://arxiv.org/abs/2612.03757)
- **Date (UTC):** 2026-12-03T11:43:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c79ddb3a4d5addd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fractal_interpolation_surface_dim.py`](src/verify_fractal_interpolation_surface_dim.py), [`lean/FractalInterpolationSurfaceDim.lean`](lean/FractalInterpolationSurfaceDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Robert Małysz ([arXiv:2612.03757](https://arxiv.org/abs/2612.03757), *Hausdorff and Minkowski dimensions of fractal interpolation surfaces*) proves equality of Hausdorff and Minkowski (box) dimensions for bilinear square-grid, Massopust triangular, and four-map fractal interpolation surfaces.

## Our Verified Contribution

1. **Universal Bilinear Surface Corner-Reproduction & Midpoint-Average Identity, Universal Fractal-Dimension Regime Characterization `N < S < N^2` (`2 < D_H = D_M = 2 + log_N(S/N) < 3`) & Zero-Axiom `[]` Sharp Massopust/Bilinear Dimension Bracket `31/12 < 2 + log_2(3/2) < 44/17` and `22/9 < 2 + log_3(5/3) < 5/2` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact integer-power dimension brackets.
2. **Bilinear Interpolation Corners/Midpoint, `N=2` (`d=3/4`) & `N=3` (`d=5/9`) Oscillation Ratios & Sharp Power-Bracket Audit (Python `0/0/0`):** certifies exact fractal scaling equations.
