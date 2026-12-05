# A bend point analysis tool for the adequate truncation of city rank-size distributions: Constructive Lean 4 Universal Rank-Size Bend-Point Split proving truncating a national catalog of `tot` municipalities at bend rank `1 <= kBend` (`kBend < tot`) separates `tot - kBend` small-town tail entries with `1 ≤ tot - kBend`, `tot - kBend < tot`, and `(tot - kBend) + kBend = tot`.

- **Original Paper:** Rolf Bergs, [arXiv:2611.38984](https://arxiv.org/abs/2611.38984)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7a9f629fd7088868`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_city_rank_bend.py`](src/verify_city_rank_bend.py), [`lean/CityRankBend.lean`](lean/CityRankBend.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rolf Bergs ([arXiv:2611.38984](https://arxiv.org/abs/2611.38984), *A bend point analysis tool for the adequate truncation of city rank-size distributions*) study A bend point analysis tool for the adequate truncation of city rank-size distributions.

## Our Verified Contribution

1. **Universal Rank-Size Bend-Point Split proving truncating a national catalog of `tot` municipalities at bend rank `1 <= kBend` (`kBend < tot`) separates `tot - kBend` small-town tail entries with `1 ≤ tot - kBend`, `tot - kBend < tot`, and `(tot - kBend) + kBend = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (City Rank-Size Bend-Point Zipf-Tail Truncation Conservation) (Python `0/0/0`, `7a9f629fd7088868`):** exact-Q/integer verification.
