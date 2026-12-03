# Sharp Logarithmic Improvements for Spectral Projections: Constructive Lean 4 Sogge Critical Kink Match at q_c = 2(n+1)/(n-1), Pointwise-Maximum Trichotomy & Dimension Monotonicity

- **Original Paper:** Cheng Zhang, [arXiv:2612.01971](https://arxiv.org/abs/2612.01971)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8266ca0d2fdaa601`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_sogge_spectral_projections.py`](src/verify_sogge_spectral_projections.py), [`lean/SoggeSpectralProjections.lean`](lean/SoggeSpectralProjections.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheng Zhang ([arXiv:2612.01971](https://arxiv.org/abs/2612.01971), *Sharp logarithmic improvements for spectral projections*) establishes sharp `L^2 -> L^q` spectral projection bounds onto shrunken windows of width `1 / log lambda` on product manifolds, manifolds without conjugate points, and Anosov manifolds, refining Sogge's universal `L^2 -> L^q` spectral projection exponent `sigma(q, n)`.

## Our Verified Contribution

1. **Sogge Critical Kink Continuity, Exact Pointwise-Maximum Trichotomy & Dimension Monotonicity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY manifold dimension `n >= 2`: (a) exact continuous kink matching at `q_c = 2(n+1)/(n-1)`: BOTH cleared branches `4*p*sigma_hi` and `4*p*sigma_lo` equal `4(n - 1)` identically (giving `sigma_c(n) = (n-1)/(2(n+1))`); (b) exact branch-difference factorization `4p(sigma_hi - sigma_lo) = (n - 1)p - 2(n + 1)r`, proving `sigma(q, n) = max(sigma_hi, sigma_lo)` with strict crossover at `q = q_c`; and (c) exact dimension monotonicity: `q_c(n) > 2` strictly decreases in `n` while `sigma_c(n) in [1/6, 1/2)` strictly increases in `n`.
2. **133-Check Sogge Kink & Trichotomy Audit across `n = 2..20` (Python `0/0/0`):** Verifies exact branch factorization `sigma_hi - sigma_lo = ((n+1)/2)(1/q_c - 1/q)` across `19` dimensions and `133` `(n, q)` points.
