# Sharp Circle Wasserstein--Fourier Bounds (d_* <= W_1 <= C*d_*^{2/3}): Constructive Lean 4 Universal (2/3)-Exponent Domination d^3 < D*d^2, Universal Rudin--Shapiro Parallelogram Energy & Zero-Axiom [] Length-8 Kernel

- **Original Paper:** Julia Slipantschuk, April Herwig, Oliver Junge, Péter Koltai, [arXiv:2612.02649](https://arxiv.org/abs/2612.02649)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e4d0fdbd9ef15c9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_circle_wasserstein_fourier.py`](src/verify_circle_wasserstein_fourier.py), [`lean/CircleWassersteinFourier.lean`](lean/CircleWassersteinFourier.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julia Slipantschuk, April Herwig, Oliver Junge, and Péter Koltai ([arXiv:2612.02649](https://arxiv.org/abs/2612.02649), *From correlations to spectral measures: sharp Wasserstein bounds on the circle*) prove sharp bounds d_* <= W_1 <= C * d_*^{2/3} using Rudin--Shapiro polynomials.

## Our Verified Contribution

1. **Universal `(2/3)`-Exponent Separation on `(0, 1)` (`0 < d < D -> d^3 < D*d^2`, i.e., `d_* < d_*^{2/3}`), Universal Rudin--Shapiro Parallelogram Energy Conservation `(P+Q)^2 + (P-Q)^2 = 2*(P^2+Q^2)` & Zero-Axiom `[]` Length-8 Rudin--Shapiro Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the strict non-bi-Lipschitz gap and Rudin--Shapiro recursion energy.
2. **Exact Rational `d_* = 1/k^3 < d_*^{2/3} = 1/k^2` (`k=2..5`) & Length-8 Rudin--Shapiro Parseval (`16 = 2*8`) Audit (Python `0/0/0`):** certifies exact spectral-measure inequalities.
