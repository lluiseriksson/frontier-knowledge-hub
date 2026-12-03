# Colliot-Thelene Conjecture on Isotropy of Quadratic Forms: Constructive Lean 4 Universal Isotropy Scaling, Hyperbolic Z[1/2] Universality & Zero-Axiom [] 2-Fold Pfister Kernel

- **Original Paper:** Artur Tursunbaev, [arXiv:2612.04284](https://arxiv.org/abs/2612.04284)
- **Date (UTC):** 2026-12-03T09:22:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9cf83f76738fc79`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_colliot_thelene_quadratic_isotropy.py`](src/verify_colliot_thelene_quadratic_isotropy.py), [`lean/ColliotTheleneQuadraticIsotropy.lean`](lean/ColliotTheleneQuadraticIsotropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Artur Tursunbaev ([arXiv:2612.04284](https://arxiv.org/abs/2612.04284), *The Colliot-Thelene conjecture on the isotropy of quadratic forms*) proves that a nondegenerate quadratic form over a regular semilocal domain `R` with `2 in R^x` that is isotropic over `Frac(R)` is already isotropic over `R`.

## Our Verified Contribution

1. **Universal Isotropy Denominator-Clearing Homogeneity, Universal Hyperbolic-Plane `Z[1/2]` Universality `(m+1)^2 - (m-1)^2 = 4m` & Zero-Axiom `[]` 2-Fold Pfister Norm Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves scaling invariance of ternary isotropic vectors, proves the `2 in R^x` hyperbolic universality identity, and kernel-certifies primitive integral isotropic witnesses plus exact `<<2,3>>` Pfister norm multiplicativity with zero axioms.
2. **Exact Rational-to-Primitive Clearing & 2-Fold Pfister Quaternion Norm Audit (Python `0/0/0`):** verifies denominator clearing `(3/7,6/7,3/7) -> (1,2,1)`, 3 Pfister pairs, and 41-point hyperbolic universality.
