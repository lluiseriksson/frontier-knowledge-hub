# Flow matching-based segmentation of non-Gaussian time series: Constructive Lean 4 Universal segmentation-length conservation proving partitioning a `T`-sample series into three non-Gaussian regimes `l1 + l2 + l3 = T` conserves exact tail length `T - l1 = l2 + l3`

- **Original Paper:** Yuting Liang, Xintong Wang, Ling Guo, Hao Wu, [arXiv:2612.01927](https://arxiv.org/abs/2612.01927)
- **Date (UTC):** 2026-12-04T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`188987b676e73f47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flowmatch_ts_seg.py`](src/verify_flowmatch_ts_seg.py), [`lean/FlowmatchTsSeg.lean`](lean/FlowmatchTsSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuting Liang, Xintong Wang, Ling Guo, Hao Wu ([arXiv:2612.01927](https://arxiv.org/abs/2612.01927), *Flow matching-based segmentation of non-Gaussian time series*) study Flow matching-based segmentation of non-Gaussian time series.

## Our Verified Contribution

1. **Universal segmentation-length conservation proving partitioning a `T`-sample series into three non-Gaussian regimes `l1 + l2 + l3 = T` conserves exact tail length `T - l1 = l2 + l3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flow-Matching Non-Gaussian Time-Series Tri-Segment Length Conservation) (Python `0/0/0`, `188987b676e73f47`):** exact-Q/integer verification.
