# Higher-Genus Motivic Height Zeta Functions for Weighted Projective Stacks: Constructive Lean 4 Proofs of Rationality Recurrence, L=1 Pole Cancellation & Degree-Zero Binomial Collapse

- **Original Paper:** Bilal Aytekin, [arXiv:2612.00856](https://arxiv.org/abs/2612.00856)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4eb84b2c24142abe`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_weighted_stack_motivic_zeta.py`](src/verify_weighted_stack_motivic_zeta.py), [`lean/WeightedStackMotivicZeta.lean`](lean/WeightedStackMotivicZeta.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bilal Aytekin ([arXiv:2612.00856](https://arxiv.org/abs/2612.00856), *Higher-genus motivic height zeta functions for weighted projective stacks*) proves `Theorem theorem:intro-rationality` (`thm:fac-of-mot-ht-zeta`: explicit rational expression `Z_{λ,C}(t) = Q_{λ,C}(t)(1 - L t) / (P_C(t)(1 - L^{|λ|} t))` with `deg Q <= c_0 + 1`) and `Proposition proposition:degree-zero` (torsion-weighted inclusion-exclusion formula for `{W_0}`).

## Our Verified Contribution

1. **Constructive Rationality Recurrence, Exact `L = 1` Pole Cancellation & Degree-Zero Binomial Collapse (Lean 4):** Proves `(L - 1) * geomSum L a = L^a - 1` and exact divisibility of BOTH coefficients `(L^{r0} - 1)` and `(L^d - L^{r0})` of Aytekin's numerator `Q_{λ,C}(t)` by `(L - 1)` in `Z[L]`, proves the exact formal power-series annihilation `(1 - t)(1 - L^d t) * sum_{n >= c0} (L^{r0 + (n-c0)d} - 1) t^n = (L^{r0} - 1) t^{c0} + (L^d - L^{r0}) t^{c0+1}` (exact `0` for ALL `n >= c_0 + 2`!), AND proves `binomSum (L - 1) M M = L^M` (`proposition:degree-zero` `[P^N]` collapse)!
2. **40-Regime Exact Formal Series & 36-Case Torsion Inclusion-Exclusion Audit (Python `0/0/0`):** Verifies exact series expansion `Q(t)/((1-t)(1-L^d t))` against `{W_n}` for `c_0 + 14` terms across `40` `(weights, g, L)` regimes plus `36` torsion-weighted inclusion-exclusion checks (`|[Jac C][m]| = m^{2g}`).
