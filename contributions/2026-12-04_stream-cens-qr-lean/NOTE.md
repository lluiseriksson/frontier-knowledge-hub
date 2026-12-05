# Censored quantile regression for streaming data: Constructive Lean 4 Universal Streaming Censoring Conservation proving observed failure events `1 <= nEv < nTot` leave strictly positive right-censored records `1 <= nTot - nEv ∧ nTot - nEv < nTot` conserving `nEv + (nTot - nEv) = nTot`.

- **Original Paper:** Ying Huang, Huijuan Ma, Baoxue Zhang, Qi Zheng, [arXiv:2612.04839](https://arxiv.org/abs/2612.04839)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c2a65e0e04ffac4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stream_cens_qr.py`](src/verify_stream_cens_qr.py), [`lean/StreamCensQr.lean`](lean/StreamCensQr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ying Huang, Huijuan Ma, Baoxue Zhang, Qi Zheng ([arXiv:2612.04839](https://arxiv.org/abs/2612.04839), *Censored quantile regression for streaming data*) study Censored quantile regression for streaming data.

## Our Verified Contribution

1. **Universal Streaming Censoring Conservation proving observed failure events `1 <= nEv < nTot` leave strictly positive right-censored records `1 <= nTot - nEv ∧ nTot - nEv < nTot` conserving `nEv + (nTot - nEv) = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Streaming Right-Censored Survival Sample Observed-vs-Censored Partition) (Python `0/0/0`, `c2a65e0e04ffac4b`):** exact-Q/integer verification.
