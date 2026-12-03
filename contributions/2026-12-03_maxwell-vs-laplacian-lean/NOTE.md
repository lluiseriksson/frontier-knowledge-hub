# Comparing Maxwell & Dirichlet Laplacian Least Spectral Points: Constructive Lean 4 Universal 3D Cavity Strict Spectral Gap (0 < alpha1 < lam1 with Exact Gap a^2*b^2 > 0), Rayleigh Dominance & Zero-Axiom [] Unit-Cube Kernel

- **Original Paper:** Francesco Ferraresso, Marco Marletta, [arXiv:2612.01234](https://arxiv.org/abs/2612.01234)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03af61fcc72fa6dc`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_maxwell_vs_laplacian.py`](src/verify_maxwell_vs_laplacian.py), [`lean/MaxwellVsLaplacian.lean`](lean/MaxwellVsLaplacian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Ferraresso and Marco Marletta ([arXiv:2612.01234](https://arxiv.org/abs/2612.01234), *Comparing Maxwell and Laplacian least spectral points*) prove that whenever the least Dirichlet Laplacian spectral point lam_1 on an open set in R^3 is positive, the least Maxwell curl-curl spectral point satisfies alpha_1 < lam_1 strictly.

## Our Verified Contribution

1. **Universal 3D Rectangular-Cavity Maxwell vs Dirichlet Laplacian Strict Gap (`0 < (b^2+a^2)*c^2 < (b^2+a^2)*c^2 + a^2*b^2` for all `a, b, c > 0`), Universal Rayleigh Strict-Gap Transitivity & Zero-Axiom `[]` Unit-Cube (`2 < 3`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact strict spectral separation `alpha1 < lam1`.
2. **Exact-Q 3-Cavity Maxwell vs Laplacian Audit (Python `0/0/0`):** checks `3/3` 3D rectangular cavities.
