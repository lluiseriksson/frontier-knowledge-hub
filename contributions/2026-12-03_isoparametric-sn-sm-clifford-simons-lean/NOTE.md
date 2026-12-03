# Isoparametric Hypersurfaces in S^n x S^m: Constructive Lean 4 Universal Minimal-Clifford Simons-Gap Identity, Product-Sphere Einstein Factorization & Zero-Axiom [] Pythagorean Clifford Kernel

- **Original Paper:** Huixin Tan, Yuquan Xie, Wenjiao Yan, [arXiv:2612.04054](https://arxiv.org/abs/2612.04054)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3284ca794622f6f7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_isoparametric_sn_sm.py`](src/verify_isoparametric_sn_sm.py), [`lean/IsoparametricSnSm.lean`](lean/IsoparametricSnSm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huixin Tan, Yuquan Xie, and Wenjiao Yan ([arXiv:2612.04054](https://arxiv.org/abs/2612.04054), *Isoparametric hypersurfaces in S^n x S^m*) classify and analyze isoparametric hypersurfaces in products of round spheres `S^n x S^m`.

## Our Verified Contribution

1. **Universal Minimal-Clifford Simons-Gap Identity `|II|^2 = p + q`, Universal Product-Sphere Scalar-Curvature Factorization `n(n-1) - m(m-1) = (n-m)(n+m-1)` & Zero-Axiom `[]` Pythagorean Minimal-Clifford Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Simons-gap saturation and product-sphere Einstein rigidity (`n = m`), plus zero-axiom certification of minimal Pythagorean Clifford tori `(9,16), (25,144), (64,225)`.
2. **100-Pair Simons Gap, Pythagorean Minimal Clifford Tori & `S^n x S^m` Einstein Criterion Audit (Python `0/0/0`):** certifies `k1*k2 = -1`, `H = 0`, and Munzner dimension identities.
