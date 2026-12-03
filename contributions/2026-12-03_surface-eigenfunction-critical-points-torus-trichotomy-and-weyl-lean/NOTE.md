# Many Critical Points for Eigenfunctions on Closed Surfaces (Gu & Yau): Constructive Lean 4 Unique Torus Euler Trichotomy, Poincare-Hopf Morse Bound & S^2 Weyl Law

- **Original Paper:** Pingxin Gu & Shing-Tung Yau, [arXiv:2612.03571](https://arxiv.org/abs/2612.03571)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`511f3ca42f6ab310`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_surface_eigenfunction_critical_points.py`](src/verify_surface_eigenfunction_critical_points.py), [`lean/SurfaceEigenfunctionCriticalPoints.lean`](lean/SurfaceEigenfunctionCriticalPoints.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pingxin Gu and Shing-Tung Yau ([arXiv:2612.03571](https://arxiv.org/abs/2612.03571), *Many critical points for eigenfunctions on closed surfaces*) prove that for any smooth Riemannian metric on a closed connected orientable surface NOT diffeomorphic to the torus (`g != 1`), the number of critical points of a Laplace eigenfunction tends to infinity with its eigenvalue.

## Our Verified Contribution

1. **Unique Torus `chi = 0` Trichotomy, Morse/Poincare-Hopf Critical-Point Bound & `S^2` Weyl Dimension Law (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) complete genus trichotomy for closed connected orientable surfaces `Sigma_g`: `chi(Sigma_g) = 2 - 2*g = 0 <-> g = 1` (uniquely the torus exception!), `chi > 0 <-> g = 0` (`S^2`), `chi < 0 <-> g >= 2`; (b) exact Morse/Poincare-Hopf critical-point lower bound: `c0 - c1 + c2 = 2 - 2*g` with `c0 >= 1, c2 >= 1` forces `c1 >= 2*g` and `c0 + c1 + c2 >= 2*g + 2`; and (c) exact `S^2` spherical-harmonic Weyl cumulative dimension `sum_{l=0}^L (2*l + 1) = (L + 1)^2` and strict quadratic eigenvalue growth `l^2 < l*(l + 1) < (l + 1)^2`.
2. **326-Case Morse/Poincare-Hopf & `S^2` Weyl Spectrum Audit (Python `0/0/0`):** Audits `g = 0..50` Euler uniqueness, `275` Morse critical triples across `g = 0..10`, and `51` `S^2` Weyl cumulative dimensions.
