# Exact Weyl Formula for Rectifiable Jordan Domains: Constructive Lean 4 Strict Polya Two-Sided Monodromy Envelope, Adjoint Phase Reflection & Rectangle Unit-Square Inclusion

- **Original Paper:** Matthias Baur, [arXiv:2612.01944](https://arxiv.org/abs/2612.01944)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d6ad6651c0616ca`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_exact_weyl_jordan_domains.py`](src/verify_exact_weyl_jordan_domains.py), [`lean/ExactWeylJordanDomains.lean`](lean/ExactWeylJordanDomains.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthias Baur ([arXiv:2612.01944](https://arxiv.org/abs/2612.01944), *Exact Weyl formula for rectifiable Jordan domains*) proves that the Dirichlet Laplacian eigenvalue counting function on any bounded domain `Omega subset R^2` with rectifiable Jordan boundary satisfies the exact identity `N(lambda) = (|Omega|/(4*pi))*lambda - (1/(2*pi)) * sum_j theta_j(lambda)` where `e^{i theta_j}` (`theta_j in (0, 2*pi)`) are the non-unit eigenvalues of the adjoint boundary monodromy.

## Our Verified Contribution

1. **Strict Two-Sided Weyl-Polya Envelope, Unitary Adjoint Phase Reflection & Rectangle Lattice Inclusion (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) for ANY non-empty finite list of monodromy eigenphases `theta_j in (0, P)` (`P = 2*pi`), strict bounds `0 < sum theta_j < M * P`; (b) **exact Weyl-Polya strict two-sided envelope** directly from Baur's identity: `W_scaled - M*P < P*N < W_scaled` (immediate strict Polya upper bound `N(lambda) < (|Omega|/(4*pi))*lambda` whenever `M >= 1`!); (c) exact adjoint eigenphase reflection sum `sum theta_j + sum (P - theta_j) = M * P`; and (d) exact Dirichlet rectangle unit-square lattice inclusion certifying Polya's geometric area bound.
2. **Exact Monodromy Envelope & 25-Case Dirichlet Rectangle Polya Audit (Python `0/0/0`):** Audits `16` exact rational monodromy phase spectra plus `25` `(a, b, mu)` Dirichlet rectangles verifying exact lattice counts strictly below `(pi_lo/4)*a*b*mu`.
