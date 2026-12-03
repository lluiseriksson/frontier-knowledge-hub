# Information-Geometric Bound for the Caloric Effect: Constructive Lean 4 Universal Weighted Binet-Cauchy Fisher-Metric Positivity, Zeeman Affine Saturation & Zero-Axiom [] 3-Level Kernel

- **Original Paper:** Clebson Cruz, [arXiv:2612.03866](https://arxiv.org/abs/2612.03866)
- **Date (UTC):** 2026-12-03T09:22:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f900c101e5d0b2fb`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_info_geom_caloric_bound.py`](src/verify_info_geom_caloric_bound.py), [`lean/InfoGeomCaloricBound.lean`](lean/InfoGeomCaloricBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Clebson Cruz ([arXiv:2612.03866](https://arxiv.org/abs/2612.03866), *Information-Geometric Bound for the Caloric Effect*) derives information-geometric bounds on isothermal entropy change and adiabatic temperature response of thermal quantum systems via Kubo/thermal covariance.

## Our Verified Contribution

1. **Universal Weighted Binet-Cauchy Fisher-Metric Positivity `Var(H)*Var(M) - Cov(H,M)^2 = p1*p2*(h1*m2 - h2*m1)^2 >= 0`, Universal Zeeman Affine Saturation & Zero-Axiom `[]` 3-Level Paramagnetic Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact Binet-Cauchy identity powering the caloric Cauchy-Schwarz inequality, proves exact saturation for affine `M = a*H`, and certifies the 3-level paramagnetic Fisher determinant `7/27 > 0` with zero axioms.
2. **Exact 3-Level Thermal Fisher Determinant, Zeeman Saturation & Binet-Cauchy Audit (Python `0/0/0`):** verifies exact rational `Cov^2/Var(H) <= Var(M)` and pairwise Binet-Cauchy identity.
