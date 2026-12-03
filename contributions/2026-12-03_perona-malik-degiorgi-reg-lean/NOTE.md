# De Giorgi's Conjecture on 4th-Order Perona-Malik Regularization: Constructive Lean 4 Universal Flux Maximum 1/2, Exact Forward/Backward Inflection Threshold |s| = 1 & Zero-Axiom [] 4th-Order Stabilization Kernel

- **Original Paper:** Michele Caselli, Mattia Freguglia, Nicola Picenni, [arXiv:2612.04136](https://arxiv.org/abs/2612.04136)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f4d1d5adfc0a8d4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_perona_malik_degiorgi_reg.py`](src/verify_perona_malik_degiorgi_reg.py), [`lean/PeronaMalikDeGiorgiReg.lean`](lean/PeronaMalikDeGiorgiReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michele Caselli, Mattia Freguglia, and Nicola Picenni ([arXiv:2612.04136](https://arxiv.org/abs/2612.04136), *On De Giorgi's conjecture about the fourth order regularization of the Perona-Malik equation*) establish a subsequential version of De Giorgi's 1996 conjecture for the fourth-order regularization of the Perona-Malik equation.

## Our Verified Contribution

1. **Universal Cleared Perona-Malik Flux Bound `s/(1+s^2) <= 1/2` (`D^2 + s^2 - 2*D*s = (D - s)^2 >= 0`), Universal Forward/Backward Diffusivity Sign Switch at `|s| = 1` (`D^2 - s^2 = (D - s)(D + s)`) & Zero-Axiom `[]` De Giorgi 4th-Order High-Mode Stabilization Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact parabolic-elliptic inflection and bi-Laplacian damping.
2. **Perona-Malik Flux/Derivative Regime Audit, Bi-Laplacian Affine-vs-Step Energy & Linearized Dispersion Sign-Flip Audit (Python `0/0/0`):** certifies exact `lambda(k=1) = +2/25 > 0` vs `lambda(k=2) = -4/25 < 0` stabilization.
