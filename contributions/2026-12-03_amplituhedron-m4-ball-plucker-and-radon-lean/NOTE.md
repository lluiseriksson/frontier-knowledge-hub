# The Amplituhedron Is a Ball (m=4): Constructive Lean 4 Universal 3-Term Plucker Identity, 4-Simplex Ball Euler Law & Zero-Axiom [] Moment-Curve Gr(2,5) Kernel

- **Original Paper:** Thomas Lam, [arXiv:2612.04015](https://arxiv.org/abs/2612.04015)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d447dc7324d37b71`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_amplituhedron_ball_m4.py`](src/verify_amplituhedron_ball_m4.py), [`lean/AmplituhedronBallM4.lean`](lean/AmplituhedronBallM4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas Lam ([arXiv:2612.04015](https://arxiv.org/abs/2612.04015), *The amplituhedron is a ball*) proves that the tree amplituhedron for the physical case `m = 4` is homeomorphic to a closed ball.

## Our Verified Contribution

1. **Universal 3-Term Plucker Identity, B^4/S^3 Euler Characteristic & Zero-Axiom [] Gr_{>0}(2,5) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves the universal Plucker identity `det(a,b)det(c,d) + det(a,d)det(b,c) = det(a,c)det(b,d)`, strict Vandermonde sign positivity with `chi(B^4)=1, chi(S^3)=0`, and a zero-axiom `[]` kernel certifying all 10 positive minors and 5 Plucker relations of the moment curve in `Gr_{>0}(2,5)`.
2. **Exact Positive Vandermonde `Gr_{>0}(5,7)` & Cyclic Polytope `C(6,4)` Radon Triangulation Audit (Python `0/0/0`):** verifies exact total positivity across all 21 maximal minors of `Z_{5,7}` and exact volume conservation between the two 3-simplex Radon triangulations of `C(6,4)`.
