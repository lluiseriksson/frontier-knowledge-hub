# A multiscale phenotype-structured model of breast cancer aerotaxis: Constructive Lean 4 Universal Trough-Peak Refutation of Monotone Fronts & Mass-Preserving Transport Redistribution

- **Original Paper:** Yu Feng, Shuonan Wu, Lei Zhang, Zhennan Zhou, [arXiv:2612.03440](https://arxiv.org/abs/2612.03440)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aba7b37d2cdc7bf2`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_aerotaxis_trough_peak.py`](src/verify_aerotaxis_trough_peak.py), [`lean/AerotaxisTroughPeak.lean`](lean/AerotaxisTroughPeak.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Feng, Shuonan Wu, Lei Zhang, Zhennan Zhou ([arXiv:2612.03440](https://arxiv.org/abs/2612.03440), *A multiscale phenotype-structured model of breast cancer aerotaxis*) derive a reduced phenotype-equilibrium aerotaxis PDE proving monotone fronts for weak aerotaxis and non-monotone trough-peak aggregation at strong aerotaxis.

## Our Verified Contribution

1. **Universal Trough-Peak Refutation of Monotone Fronts & Mass-Preserving Transport Redistribution (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Mass-Conserving Monotone vs Trough-Peak Audit (Python `0/0/0`, `aba7b37d2cdc7bf2`):** exact-Q/integer verification.
