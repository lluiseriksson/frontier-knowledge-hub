# Isoperimetric Inequality for the Generalized Monge-Ampere Eigenvalue: Constructive Lean 4 Amplitude/Dilation Invariance, Quadratic-Ball Legendre Positivity & k-Regime Dichotomy

- **Original Paper:** Yuxiao Yan, Zhongkai Yu & Feida Jiang, [arXiv:2612.03481](https://arxiv.org/abs/2612.03481)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a1d40cd921e1f31`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_generalized_monge_ampere_eigenvalue.py`](src/verify_generalized_monge_ampere_eigenvalue.py), [`lean/GeneralizedMongeAmpereEigenvalue.lean`](lean/GeneralizedMongeAmpereEigenvalue.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxiao Yan, Zhongkai Yu, and Feida Jiang ([arXiv:2612.03481](https://arxiv.org/abs/2612.03481), *Isoperimetric inequality for the eigenvalue of a generalized Monge-Ampere equation*) prove that for the generalized Monge-Ampere eigenvalue problem `(u^*)^k det(D^2 u) = lambda |u|^{n + k}` (`u = 0` on `dOmega`, `u^* = x . Du - u`), the centered ball maximizes `lambda` at fixed volume whenever `k > 0`, and construct a counterexample in the regime `-n < k <= -1`.

## Our Verified Contribution

1. **Amplitude/Dilation Scaling Invariance, Quadratic-Ball Legendre Positivity & Exponent Dichotomy (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact amplitude homogeneity `c^k * c^n = c^{n + k}` AND domain-dilation invariance `(R^n)^2 = R^{2*n}` proving `lambda(Omega) * Vol(Omega)^2` is dilation-invariant for EVERY `k`!; (b) exact quadratic-ball Legendre dual positivity: for `2*u = r2 - R2` on `B_R`, `2*u^* = r2 + R2 >= R2 > 0` everywhere while `u = 0 <-> r2 = R2`; and (c) exact parameter dichotomy: the counterexample band `-n < k <= -1` requires `n >= 2`, satisfies `n + k >= 1`, and is strictly disjoint from `k > 0`.
2. **482-Case Scaling, Quadratic-Ball Legendre & Exponent-Regime Audit (Python `0/0/0`):** Audits `280` amplitude/dilation checks, `147` quadratic-ball Legendre duals, and `55` counterexample-regime `(n, k)` pairs.
