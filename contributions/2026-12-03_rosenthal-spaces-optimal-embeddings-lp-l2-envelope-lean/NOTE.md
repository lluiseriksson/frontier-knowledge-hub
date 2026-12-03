# Optimal Embeddings of Finite-Dimensional Rosenthal Spaces: Constructive Lean 4 l_{2k} <= l_2 Monotonicity, Sharp l_2/l_4 Envelope & Critical Weight Threshold n^{1/4 - 1/2}

- **Original Paper:** Daniel Pellegrino & Eduardo Teixeira, [arXiv:2612.01974](https://arxiv.org/abs/2612.01974)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`108d024003852f6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rosenthal_embeddings.py`](src/verify_rosenthal_embeddings.py), [`lean/RosenthalNormEnvelope.lean`](lean/RosenthalNormEnvelope.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Pellegrino and Eduardo Teixeira ([arXiv:2612.01974](https://arxiv.org/abs/2612.01974), *Optimal embeddings of finite-dimensional Rosenthal spaces*) resolve the Johnson–Schechtman (2004) embedding problem for symmetric Rosenthal spaces `X_{p, w}^n` (`p > 2`, norm `max(||x||_p, w ||x||_2)`) in the nontrivial weight regime `n^{1/p - 1/2} <= w <= 1` (`Corollary cor:sections`, `eq:sections`, `eq:separation`).

## Our Verified Contribution

1. **Dimension-Universal `ℓ_{2k} ≤ ℓ_2` Monotonicity & Exact Rosenthal `X_{4,w}^n` Threshold Boundary (Lean 4):** Proves constructively (`0 Classical.choice`, `2/2` theorems): (a) for EVERY dimension `n`, EVERY even `p = 2k >= 2`, and EVERY `a : Nat -> Nat` (`a_i = x_i^2`), `sum_i a_i^k <= (sum_i a_i)^k` (`||x||_{2k} <= ||x||_2`); AND (b) exact reverse Cauchy–Schwarz `(sum_i a_i)^2 <= n * sum_i a_i^2` (`||x||_2^4 <= n ||x||_4^4`, sharp on flat vectors!), yielding the exact Rosenthal collapse threshold `num^4 * n <= den^4 -> num^4 (sum a_i)^2 <= den^4 sum a_i^2` pinpointing the lower endpoint `w = n^{1/4 - 1/2}` of `Corollary cor:sections`!
2. **665-Check Multi-Exponent `ℓ_2`/`ℓ_p` Envelope & `cor:sections` Exponent Audit (Python `0/0/0`):** Audits `660` exact integer vectors across `n = 2..5, p = 4, 6, 8` (including `e_1` and `(1,...,1)` sharpness) plus `5` exact rational `cor:sections` separation-exponent checks.
