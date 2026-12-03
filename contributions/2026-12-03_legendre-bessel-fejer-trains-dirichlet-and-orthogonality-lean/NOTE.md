# Legendre-Bessel Fourier Analysis & Discrete Translation Symmetry: Constructive Lean 4 Dirichlet Train Factorization, Fejer N^2 Peak Law & Zero-Axiom [] P_0..P_4 Orthogonality Kernel

- **Original Paper:** Enrico Celeghini, Manuel Gadella & Mariano A. del Olmo, [arXiv:2612.04206](https://arxiv.org/abs/2612.04206)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f32db3f07ffd3b63`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_legendre_bessel_fejer_trains.py`](src/verify_legendre_bessel_fejer_trains.py), [`lean/LegendreBesselFejerTrains.lean`](lean/LegendreBesselFejerTrains.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enrico Celeghini, Manuel Gadella, and Mariano A. del Olmo ([arXiv:2612.04206](https://arxiv.org/abs/2612.04206), *Legendre-Bessel Fourier Analysis and Discrete Translation Symmetry*) show that the Fourier transform of a finite phase-weighted translation train factorizes into the elementary transform times a shifted Dirichlet factor, while the spectral intensity is modulated by the Fejer kernel.

## Our Verified Contribution

1. **Universal Dirichlet Train Factorization, Fejer `N^2` Peak Law & Zero-Axiom `[]` `P_0..P_4` Legendre Orthogonality Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal Dirichlet train factorization `(z - 1) * D_N(z) = z^N - 1` for EVERY `z : Int, N : Nat`; (b) universal Fejer triangular-weight sum `sum_{j=-(N-1)}^{N-1} (N - |j|) = N^2` (`F_N(1) = N^2`); and (c) **ZERO-AXIOM `[]`** exact cleared-integer orthogonality and diagonal norms `2/(2n+1)` of Legendre polynomials `P_0..P_4` on `[-1, 1]`.
2. **`N = 1..12` Dirichlet/Fejer Laurent Autocorrelation & 49-Pair `P_0..P_6` Rational Orthogonality Audit (Python `0/0/0`):** Verifies `D_N(z)^2 == sum (N - |j|) z^{j+N-1}` for `N = 1..12` and exact Legendre orthogonality across all 49 pairs `(m, n) in {0..6}^2`.
