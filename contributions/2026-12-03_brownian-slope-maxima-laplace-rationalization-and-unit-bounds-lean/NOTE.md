# Brownian Local Maxima Slope-Laplace Transform: Constructive Lean 4 Exact Rationalization, (mu,nu)-Symmetry & Sharp (0,1) Bounds

- **Original Paper:** Christophe Leuridan, [arXiv:2612.02059](https://arxiv.org/abs/2612.02059)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60e297ae2fa05d20`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_brownian_slope_maxima.py`](src/verify_brownian_slope_maxima.py), [`lean/BrownianSlopeMaxima.lean`](lean/BrownianSlopeMaxima.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christophe Leuridan ([arXiv:2612.02059](https://arxiv.org/abs/2612.02059)) studies the Laplace transform of Brownian local maxima with two-sided slope constraints `(μ, ν)`, obtaining the closed-form expression `1 - (a - μ)/(ν + b) = 1 - (a - μ)(b - ν)/(2β)` where `a^2 = μ^2 + 2β` and `b^2 = ν^2 + 2β`.

## Our Verified Contribution

1. **Exact Rationalization, `(μ, ν)`-Symmetry & Sharp `μ + ν > 0` Unit-Interval Bounds (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively over arbitrary `a, b, μ, ν, β : Int` satisfying `a^2 = μ^2 + 2β`, `b^2 = ν^2 + 2β`: (a) cleared-denominator equivalence `((ν+b)-(a-μ))(2β) = (2β-(a-μ)(b-ν))(ν+b)` and `(a-μ)(a+μ) = (b-ν)(b+ν)`; (b) strict `(0, 1)` transform bounds `0 < (a-μ)(b-ν) < 2β` whenever `β > 0, a > 0, b > 0, μ + ν > 0`; and (c) exact boundary degeneration `(a-μ)(a-(-μ)) = 2β` at `μ + ν = 0`.
2. **509-Check Exact Pythagorean Parameter Audit (Python `0/0/0`):** Audits 509 exact rational Pythagorean triples `(a^2 - μ^2 = 2β = b^2 - ν^2)` verifying exact rationalization, `(μ, ν)`-symmetry, and `(0, 1)` bounds.
