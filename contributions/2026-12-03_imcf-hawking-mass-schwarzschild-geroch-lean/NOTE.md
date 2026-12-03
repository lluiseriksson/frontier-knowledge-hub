# Scalar Curvature & Inverse Mean Curvature Flow for Continuous Metrics: Constructive Lean 4 Universal Geroch Traceless-|A^0|^2 SOS, Schwarzschild Hawking-Mass Invariance & Zero-Axiom [] Penrose Horizon Kernel

- **Original Paper:** Mattia Fogagnolo, Giorgio Gatti, Alessandra Pluda, [arXiv:2612.04138](https://arxiv.org/abs/2612.04138)
- **Date (UTC):** 2026-12-03T10:29:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cfb0042545da6282`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_imcf_hawking_mass_schwarzschild.py`](src/verify_imcf_hawking_mass_schwarzschild.py), [`lean/IMCFHawkingMassSchwarzschild.lean`](lean/IMCFHawkingMassSchwarzschild.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mattia Fogagnolo, Giorgio Gatti, and Alessandra Pluda ([arXiv:2612.04138](https://arxiv.org/abs/2612.04138), *Scalar curvature, Inverse Mean Curvature Flow for continuous metrics and applications*) extend Inverse Mean Curvature Flow and Geroch-Hawking monotonicity methods to continuous metrics with nonnegative scalar curvature.

## Our Verified Contribution

1. **Universal Geroch Traceless Second Fundamental Form Nonnegativity `2|A|^2 - H^2 = (k1 - k2)^2 >= 0`, Universal Schwarzschild Coordinate-Sphere Hawking-Mass Invariance `m_H(S_r) = M` & Zero-Axiom `[]` Riemannian Penrose Horizon Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the algebraic core of Geroch monotonicity and radial constancy of Schwarzschild Hawking mass.
2. **50-Sphere Schwarzschild IMCF Hawking-Mass Invariance, 121-Pair Geroch SOS & Isotropic Harmonic Conformal-Factor Audit (Python `0/0/0`):** certifies exact `m_H(S_r) = M` across 50 `(M, r)` pairs and `R = 0` harmonic conformal factor.
