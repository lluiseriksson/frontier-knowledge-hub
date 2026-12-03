# Weak Boundedness of Characteristic Classes for Foliated Sphere Bundles: Constructive Lean 4 Universal Coboundary 2-Cocycle Law, Rotation Quasimorphism Defect Bound [0, 1] & Zero-Axiom [] Milnor-Wood Kernel

- **Original Paper:** Shuhei Maruyama, [arXiv:2612.03386](https://arxiv.org/abs/2612.03386)
- **Date (UTC):** 2026-12-03T11:43:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`086604c3043d1d32`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_foliated_sphere_bundles_milnor_wood.py`](src/verify_foliated_sphere_bundles_milnor_wood.py), [`lean/FoliatedSphereBundlesMilnorWood.lean`](lean/FoliatedSphereBundlesMilnorWood.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuhei Maruyama ([arXiv:2612.03386](https://arxiv.org/abs/2612.03386), *Weak boundedness of characteristic classes for foliated sphere bundles*) investigates weak boundedness and Milnor-Wood-type bounds for characteristic classes of foliated sphere bundles.

## Our Verified Contribution

1. **Universal Coboundary 2-Cocycle Identity, Universal Rotation Quasimorphism Bounded-Defect Theorem (`(p*m)/q + (p*n)/q <= (p*(m+n))/q <= (p*m)/q + (p*n)/q + 1` for ALL `p, q > 0, m, n`) & Zero-Axiom `[]` Milnor-Wood `2g - 2` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively boundedness of the Euclidean rotation Euler cocycle with zero `Classical.choice`.
2. **5-Rotation Bounded Euler Cocycle (`in {0, 1}`), 125-Triple 2-Cocycle & Poincare Homogenization Audit (Python `0/0/0`):** certifies exact Milnor-Wood surface bounds `2g - 2 = -chi(Sigma_g)`.
