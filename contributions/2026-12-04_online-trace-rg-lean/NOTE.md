# Online inference of generalized high-dimensional trace regression with streaming data: Constructive Lean 4 Universal Low-Rank Factorization Compression proving whenever `r * (p1 + p2) < p1 * p2`, low-rank matrix parametrization strictly saves `1 <= p1 * p2 - r * (p1 + p2)` entries below full dense matrix size with exact balance `r * (p1 + p2) + (p1 * p2 - r * (p1 + p2)) = p1 * p2`.

- **Original Paper:** Ling Peng, Yue Wang, Xiaohui Liu, Heng Lian, [arXiv:2612.04897](https://arxiv.org/abs/2612.04897)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a8e876810e97e05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_online_trace_rg.py`](src/verify_online_trace_rg.py), [`lean/OnlineTraceRg.lean`](lean/OnlineTraceRg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ling Peng, Yue Wang, Xiaohui Liu, Heng Lian ([arXiv:2612.04897](https://arxiv.org/abs/2612.04897), *Online inference of generalized high-dimensional trace regression with streaming data*) study Online inference of generalized high-dimensional trace regression with streaming data.

## Our Verified Contribution

1. **Universal Low-Rank Factorization Compression proving whenever `r * (p1 + p2) < p1 * p2`, low-rank matrix parametrization strictly saves `1 <= p1 * p2 - r * (p1 + p2)` entries below full dense matrix size with exact balance `r * (p1 + p2) + (p1 * p2 - r * (p1 + p2)) = p1 * p2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Rank High-Dimensional Matrix Trace-Regression Parameter Savings) (Python `0/0/0`, `3a8e876810e97e05`):** exact-Q/integer verification.
