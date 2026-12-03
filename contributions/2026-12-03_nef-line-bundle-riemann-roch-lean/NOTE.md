# Negative Powers of Nef Line Bundles of Numerical Dimension One: Constructive Lean 4 Universal Affine Surface Riemann-Roch Collapse (L^2 = 0), Universal P^1 x P^1 Nef-Cone Boundary Characterization & Zero-Axiom [] Growth Kernel

- **Original Paper:** Xinyu Du, [arXiv:2612.03310](https://arxiv.org/abs/2612.03310)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9051a84932c37d0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nef_line_bundle_riemann_roch.py`](src/verify_nef_line_bundle_riemann_roch.py), [`lean/NefLineBundleRiemannRoch.lean`](lean/NefLineBundleRiemannRoch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyu Du ([arXiv:2612.03310](https://arxiv.org/abs/2612.03310), *Negative powers of nef line bundles*) proves uniform `O(log(m+1))` bounds on `h^1(Y, P (x) L^{-m})` for numerical-dimension-one nef line bundles with nef dimension greater than one.

## Our Verified Contribution

1. **Universal Numerical-Dimension-1 (`L^2 = 0`) Surface Riemann-Roch Affine Collapse `2*chi(L^{-m}) = 2*chi(O_Y) + m*(L·K)` (vanishing `m^2` term, constant step `L·K`), Universal `P^1 x P^1` Nef-Cone Positivity & `nu(L) = 1` Boundary Rays (`L^2 = 0 <-> a = 0 v b = 0`) & Zero-Axiom `[]` `nu = 1` Linear vs `nu = 2` Quadratic Growth Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why `L^2 = 0` eliminates quadratic Riemann-Roch growth.
2. **`P^1 x P^1` `O(-m, 0)` Linear (`chi = 1 - m`) vs `O(-m, -m)` Quadratic (`chi = (m - 1)^2`) Riemann-Roch & Nef-Cone Audit (Python `0/0/0`):** certifies exact cohomology Euler characteristics.
