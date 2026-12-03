# How Not to Anonymize Search Logs: Constructive Lean 4 Universal Deterministic k-Thresholding Adjacent-Dataset Boundary Leak Theorem (Not eps-DP)

- **Original Paper:** Kareem Amin, Alessandro Epasto, Alex Kulesza, Yurii Sushko, Sergei Vassilvitskii, [arXiv:2612.02344](https://arxiv.org/abs/2612.02344)
- **Date (UTC):** 2026-12-03T17:03:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9cb6c7b1d4896236`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_search_log_anon_fail.py`](src/verify_search_log_anon_fail.py), [`lean/SearchLogAnonFail.lean`](lean/SearchLogAnonFail.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kareem Amin, Alessandro Epasto, Alex Kulesza, Yurii Sushko, Sergei Vassilvitskii ([arXiv:2612.02344](https://arxiv.org/abs/2612.02344), *How Not to Anonymize Search Logs*) demonstrate privacy failures of naive frequency-thresholding search-log anonymization schemes under DMA data sharing.

## Our Verified Contribution

1. **Universal Deterministic k-Thresholding Adjacent-Dataset Boundary Leak Theorem (Not eps-DP) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Threshold-Boundary Differencing Leak Audit (Python `0/0/0`, `9cb6c7b1d4896236`):** exact-Q/integer verification.
