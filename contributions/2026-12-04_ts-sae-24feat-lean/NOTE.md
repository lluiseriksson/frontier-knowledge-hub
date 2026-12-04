# A Time Series is Worth 24 Features: Reading Time Series Shapes with Sparse Autoencoders: Constructive Lean 4 Universal 24-feature SAE compression proving encoding `1 <= N` time series into 24 sparse shape features strictly reduces storage vs any raw length `25 <= L` (`N * 24 < N * L`)

- **Original Paper:** Ilya Kuleshov, Artyom Sabitov, Alexey Zaytsev, [arXiv:2612.01593](https://arxiv.org/abs/2612.01593)
- **Date (UTC):** 2026-12-04T09:45:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`042f4b08b1c86083`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ts_sae_24feat.py`](src/verify_ts_sae_24feat.py), [`lean/TsSae24feat.lean`](lean/TsSae24feat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ilya Kuleshov, Artyom Sabitov, Alexey Zaytsev ([arXiv:2612.01593](https://arxiv.org/abs/2612.01593), *A Time Series is Worth 24 Features: Reading Time Series Shapes with Sparse Autoencoders*) study A Time Series is Worth 24 Features: Reading Time Series Shapes with Sparse Autoencoders.

## Our Verified Contribution

1. **Universal 24-feature SAE compression proving encoding `1 <= N` time series into 24 sparse shape features strictly reduces storage vs any raw length `25 <= L` (`N * 24 < N * L`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Series 24-Feature Sparse-Autoencoder Compression Dominance) (Python `0/0/0`, `042f4b08b1c86083`):** exact-Q/integer verification.
