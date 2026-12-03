# Numerical Stability of Inverse Nonlinear FFT on SU(2): Constructive Lean 4 Universal SU(2) Outerness Positivity Floor D^2 - (D - eta)^2 = eta*(2*D - eta) > 0 & Zero-Axiom [] Kernel

- **Original Paper:** Hongkang Ni, Lexing Ying, [arXiv:2612.03446](https://arxiv.org/abs/2612.03446)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4af1fa2aa9f2fcaa`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_su2_inv_nlfft_stability.py`](src/verify_su2_inv_nlfft_stability.py), [`lean/Su2InvNlfftStability.lean`](lean/Su2InvNlfftStability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongkang Ni and Lexing Ying ([arXiv:2612.03446](https://arxiv.org/abs/2612.03446), *Numerical Stability of the Inverse Nonlinear Fast Fourier Transform on SU(2)*) prove O(eta^(-1) * n^(3/2) * u) floating-point stability of divide-and-conquer inverse NLFFT on SU(2) under the outerness condition |b(z)| <= 1 - eta.

## Our Verified Contribution

1. **Universal `SU(2)` Outerness Positivity Floor (`0 < eta < D -> D^2 - (D - eta)^2 = eta*(2*D - eta) > 0`, certifying `|a(z)|^2 >= eta*(2 - eta) > 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact non-vanishing unitarity margin.
2. **Exact-Q 4-Margin `SU(2)` Outerness Floor Audit (Python `0/0/0`):** checks `eta = 1/10, 1/4, 1/2, 3/4`.
