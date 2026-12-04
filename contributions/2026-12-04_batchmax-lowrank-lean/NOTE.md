# BatchMax Sampling for Low-rank Factorization: Constructive Lean 4 Universal square low-rank compression theorem proving for every dimension `n` and rank `r` satisfying `2 * r < n` (`1 <= n`), factorized storage `r * (n + n)` is strictly smaller than dense storage `n * n`

- **Original Paper:** Kevin S. Miller, Luke Stovall, [arXiv:2612.00508](https://arxiv.org/abs/2612.00508)
- **Date (UTC):** 2026-12-04T07:17:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`35d046a13262dd35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_batchmax_lowrank.py`](src/verify_batchmax_lowrank.py), [`lean/BatchmaxLowrank.lean`](lean/BatchmaxLowrank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kevin S. Miller, Luke Stovall ([arXiv:2612.00508](https://arxiv.org/abs/2612.00508), *BatchMax Sampling for Low-rank Factorization*) study BatchMax Sampling for Low-rank Factorization.

## Our Verified Contribution

1. **Universal square low-rank compression theorem proving for every dimension `n` and rank `r` satisfying `2 * r < n` (`1 <= n`), factorized storage `r * (n + n)` is strictly smaller than dense storage `n * n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BatchMax Low-Rank Factorization Parameter-Compression Bound) (Python `0/0/0`, `35d046a13262dd35`):** exact-Q/integer verification.
