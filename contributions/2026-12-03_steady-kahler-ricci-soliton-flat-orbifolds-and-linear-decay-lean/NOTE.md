# Steady Kahler-Ricci Soliton Surfaces: Constructive Lean 4 Complete Classification of Cylindrical Flat 2-Orbifolds, Hamilton Conservation & Paraboloidal Linear Decay

- **Original Paper:** Hung Tran, [arXiv:2612.02051](https://arxiv.org/abs/2612.02051)
- **Date (UTC):** 2026-12-03T02:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcda6ca7cbdd0973`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_kahler_ricci_soliton_surfaces.py`](src/verify_kahler_ricci_soliton_surfaces.py), [`lean/KahlerRicciSolitonSurfaces.lean`](lean/KahlerRicciSolitonSurfaces.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hung Tran ([arXiv:2612.02051](https://arxiv.org/abs/2612.02051), *A structure theory for steady Kahler--Ricci soliton surfaces*) classifies simply connected complete steady Kahler-Ricci soliton surfaces via moment-map symplectic reduction `Sigma_c = f^{-1}(c)/S^1`, establishing the Gauss-Bonnet dichotomy between paraboloidal ends (resolutions of `C^2/G`, with linear scalar curvature decay) and cylindrical ends (isotrivial elliptic surfaces), alongside isometry-group toricity.

## Our Verified Contribution

1. **Complete Flat 2-Orbifold Classification for Cylindrical Ends, Hamilton Bounds & Linear Decay (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) Hamilton's steady soliton conservation law `S + |grad f|^2 = C_0` yields uniform bounds `S, |grad f|^2 <= C_0` with `S = C_0 iff grad f = 0`; (b) **complete classification of 3-cone-point flat spherical 2-orbifolds** (`1/m1 + 1/m2 + 1/m3 = 1`, `2 <= m1 <= m2 <= m3`): solutions are EXCLUSIVELY `(2,3,6)`, `(2,4,4)`, and `(3,3,3)`; (c) **uniqueness of the 4-cone-point flat elliptic pillowcase** (`1/m1 + 1/m2 + 1/m3 + 1/m4 = 2`): exclusively `(2,2,2,2)`; and (d) exact paraboloidal linear scalar-curvature decay bound `S(t) * (c*t) < S_0 * A_0` and `S(t) < S_0` under positive reduced area growth `A(t) = A_0 + c*t`.
2. **Complete Orbifold Dichotomy (`chi_orb = 0` vs `chi_orb > 0` ADE) & Decay Audit (Python `0/0/0`):** Exhaustively verifies all flat (`chi_orb = 0`) and spherical ADE paraboloidal (`(2,2,m), (2,3,3), (2,3,4), (2,3,5)`) orbifold Euler characteristics, impossibility for `r <= 2` / `r >= 5` / `g >= 1, r >= 1`, plus 41 Hamilton and linear-decay checks.
