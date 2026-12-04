# Randomized Incremental Tensor Train Decomposition with Applications to Dynamic Mode Decomposition: Constructive Lean 4 Universal 3-Way Tensor-Train Storage Savings proving whenever TT-rank obeys `r * r + 2 * r < n * n` (`1 <= n`), 3-core TT storage `n * r + n * r * r + n * r` is strictly smaller than full dense tensor size `n * (n * n)`

- **Original Paper:** Mariana Martínez Aguilar, Hussam Al Daas, Laura Grigori, [arXiv:2612.06048](https://arxiv.org/abs/2612.06048)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11a523fcc866f66b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rand_inc_tt_dmd.py`](src/verify_rand_inc_tt_dmd.py), [`lean/RandIncTtDmd.lean`](lean/RandIncTtDmd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mariana Martínez Aguilar, Hussam Al Daas, Laura Grigori ([arXiv:2612.06048](https://arxiv.org/abs/2612.06048), *Randomized Incremental Tensor Train Decomposition with Applications to Dynamic Mode Decomposition*) study Randomized Incremental Tensor Train Decomposition with Applications to Dynamic Mode Decomposition.

## Our Verified Contribution

1. **Universal 3-Way Tensor-Train Storage Savings proving whenever TT-rank obeys `r * r + 2 * r < n * n` (`1 <= n`), 3-core TT storage `n * r + n * r * r + n * r` is strictly smaller than full dense tensor size `n * (n * n)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Randomized Incremental Tensor-Train 3-Way Storage Compression Bound) (Python `0/0/0`, `11a523fcc866f66b`):** exact-Q/integer verification.
