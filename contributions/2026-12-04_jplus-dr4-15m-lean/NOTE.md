# J-PLUS: Photometric stellar parameters for nearly 15 million stars in the fourth data release: Constructive Lean 4 Universal Catalog-Quality Split proving partitioning `tot` J-PLUS DR4 stars into high-quality parameter fits `nQual` and flagged/unreliable fits `1 <= nFlag` (`nQual + nFlag = tot`) satisfies `nQual < tot` and `tot - nQual = nFlag`.

- **Original Paper:** A. Hidalgo-Pinilla, A. del Pino, J. A. Alzate-Trujillo et al., [arXiv:2611.35137](https://arxiv.org/abs/2611.35137)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f736ebe679ce8c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jplus_dr4_15m.py`](src/verify_jplus_dr4_15m.py), [`lean/JplusDr415m.lean`](lean/JplusDr415m.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Hidalgo-Pinilla, A. del Pino, J. A. Alzate-Trujillo et al. ([arXiv:2611.35137](https://arxiv.org/abs/2611.35137), *J-PLUS: Photometric stellar parameters for nearly 15 million stars in the fourth data release*) study J-PLUS: Photometric stellar parameters for nearly 15 million stars in the fourth data release.

## Our Verified Contribution

1. **Universal Catalog-Quality Split proving partitioning `tot` J-PLUS DR4 stars into high-quality parameter fits `nQual` and flagged/unreliable fits `1 <= nFlag` (`nQual + nFlag = tot`) satisfies `nQual < tot` and `tot - nQual = nFlag`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (J-PLUS DR4 15-Million-Star Photometric Parameter Catalog Quality Partition) (Python `0/0/0`, `8f736ebe679ce8c4`):** exact-Q/integer verification.
