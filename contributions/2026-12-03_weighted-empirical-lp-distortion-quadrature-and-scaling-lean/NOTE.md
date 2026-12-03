# Weighted Empirical Approximation of L_p Norms (p in (1,2)): Constructive Lean 4 Bilateral Distortion Ratio, Exact Weighted Quadrature & Sample-Complexity Monotonicity

- **Original Paper:** Feng Dai & Egor Kosov, [arXiv:2612.02223](https://arxiv.org/abs/2612.02223)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a12b670254dbed47`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_weighted_empirical_lp.py`](src/verify_weighted_empirical_lp.py), [`lean/WeightedEmpiricalLp.lean`](lean/WeightedEmpiricalLp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Feng Dai and Egor Kosov ([arXiv:2612.02223](https://arxiv.org/abs/2612.02223), *Weighted empirical approximation of `L_p` norms for `p ∈ (1, 2)`*) prove that every `N`-dimensional subspace of `L_p(Ω, μ)` admits an `(1 ± ε)` weighted empirical approximation with `m <= C (p - 1)^{-2} ε^{-2} N` sample points.

## Our Verified Contribution

1. **Bilateral Distortion Condition Ratio, Exact Weighted Empirical Quadrature & Sample-Complexity Monotonicity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) cleared-denominator bilateral distortion sandwiching and equal-empirical-norm condition bound `(q - r) I_f <= (q + r) I_g` (`ε = r / q`); (b) exact 2-point weighted empirical `L_2` quadrature identity (`λ_0 = λ_1 = 3`) on the 6-point parity subspace; and (c) strict quadratic monotonicity `0 < d1 < d2 → d1^2 < d2^2` governing the Dai–Kosov `(p - 1)^{-2} ε^{-2}` sample scaling.
2. **357-Check Exact Rational Empirical `L_p` Audit (Python `0/0/0`):** Audits 228 bilateral distortion sandwiches, 81 exact weighted-empirical `L_2`/`L_1` quadratures, and 48 Dai–Kosov sample-complexity monotonicity checks.
