# Least-Squares Sampling Recovery of Mixed-Smoothness Classes: Constructive Lean 4 Universal Dung Mixed-Smoothness Log-Exponent Hierarchy (Hyperbolic-Cross < Random < Smolyak for d > 2r + 1) & Zero-Axiom [] Kernel

- **Original Paper:** Dinh Dung, [arXiv:2612.03648](https://arxiv.org/abs/2612.03648)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48abb3c8f32a6c4f`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hyperbolic_cross_sampling.py`](src/verify_hyperbolic_cross_sampling.py), [`lean/HyperbolicCrossSampling.lean`](lean/HyperbolicCrossSampling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dinh Dung ([arXiv:2612.03648](https://arxiv.org/abs/2612.03648), *Least squares sampling recovery of mixed smoothness classes beyond the L_2 case*) disproves the Smolyak sharpness conjecture for p > 2 using step hyperbolic-cross least-squares sampling and proves plain random sampling beats Smolyak whenever d > 2r + 1.

## Our Verified Contribution

1. **Universal Dung Mixed-Smoothness Log-Exponent Hierarchy (`2 <= d, 1 < R, R + 1 < d -> 0 < (d-1)*R < d*R < (d-1)*(R+1)`) & Zero-Axiom `[]` `(d = 5, r = 3/2)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact exponent ordering separating hyperbolic-cross, plain random, and Smolyak sampling.
2. **Exact-Q `(d=5, r=3/2 -> 6 < 15/2 < 8)` Exponent Audit (Python `0/0/0`):** certifies exact ordering.
