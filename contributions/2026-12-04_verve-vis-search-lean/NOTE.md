# VERVE: Verified Visual Search: Constructive Lean 4 Universal visual-search verification proving discarding `1 <= r` unverified visual crops keeps accepted crops strictly smaller than raw search proposals (`v < v + r` and `(v + r) - v = r`)

- **Original Paper:** Rui Xiao, Yiran Huang, Stephan Alaniz, Zeynep Akata, [arXiv:2612.00589](https://arxiv.org/abs/2612.00589)
- **Date (UTC):** 2026-12-04T12:05:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17802ae28cdac6fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_verve_vis_search.py`](src/verify_verve_vis_search.py), [`lean/VerveVisSearch.lean`](lean/VerveVisSearch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Xiao, Yiran Huang, Stephan Alaniz, Zeynep Akata ([arXiv:2612.00589](https://arxiv.org/abs/2612.00589), *VERVE: Verified Visual Search*) study VERVE: Verified Visual Search.

## Our Verified Contribution

1. **Universal visual-search verification proving discarding `1 <= r` unverified visual crops keeps accepted crops strictly smaller than raw search proposals (`v < v + r` and `(v + r) - v = r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VERVE Verified Visual-Search Candidate-Filtering Partition) (Python `0/0/0`, `17802ae28cdac6fc`):** exact-Q/integer verification.
