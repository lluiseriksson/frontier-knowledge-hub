# Order-Marginalized Scoring for Any-Order Autoregressive Models: Constructive Lean 4 Universal order-marginalization stability bound proving the two-order average log-score `(s1 + s2)/2` is sandwiched cleanly between worst-order and best-order decoding scores (`2 * min s1 s2 <= s1 + s2 <= 2 * max s1 s2` on `Int`)

- **Original Paper:** Arthur Deng, Sebastian Thrun, [arXiv:2612.02848](https://arxiv.org/abs/2612.02848)
- **Date (UTC):** 2026-12-04T04:51:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8673c3186a15f345`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_order_marg_ao.py`](src/verify_order_marg_ao.py), [`lean/OrderMargAo.lean`](lean/OrderMargAo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arthur Deng, Sebastian Thrun ([arXiv:2612.02848](https://arxiv.org/abs/2612.02848), *Order-Marginalized Scoring for Any-Order Autoregressive Models*) study Order-Marginalized Scoring for Any-Order Autoregressive Models.

## Our Verified Contribution

1. **Universal order-marginalization stability bound proving the two-order average log-score `(s1 + s2)/2` is sandwiched cleanly between worst-order and best-order decoding scores (`2 * min s1 s2 <= s1 + s2 <= 2 * max s1 s2` on `Int`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Order-Marginalized Any-Order Autoregressive Log-Score Sandwich Bound) (Python `0/0/0`, `8673c3186a15f345`):** exact-Q/integer verification.
