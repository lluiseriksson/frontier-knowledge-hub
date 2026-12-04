# Thousandfold Faster Searches via Screened Multiplicative Matched Filtering: Constructive Lean 4 Universal template-screening speedup law proving screening down candidate templates (`nScr < nFull`) strictly lowers total matched-filter inner-product cost (`C * nScr < C * nFull`) for every positive template cost `1 <= C`

- **Original Paper:** Keisi Kacanja, Alexander H. Nitz, [arXiv:2612.00650](https://arxiv.org/abs/2612.00650)
- **Date (UTC):** 2026-12-04T07:17:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07f8cfbaa76b7699`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_screened_match_filt.py`](src/verify_screened_match_filt.py), [`lean/ScreenedMatchFilt.lean`](lean/ScreenedMatchFilt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keisi Kacanja, Alexander H. Nitz ([arXiv:2612.00650](https://arxiv.org/abs/2612.00650), *Thousandfold Faster Searches via Screened Multiplicative Matched Filtering*) study Thousandfold Faster Searches via Screened Multiplicative Matched Filtering.

## Our Verified Contribution

1. **Universal template-screening speedup law proving screening down candidate templates (`nScr < nFull`) strictly lowers total matched-filter inner-product cost (`C * nScr < C * nFull`) for every positive template cost `1 <= C` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Screened Multiplicative Matched-Filtering Search-Cost Dominance) (Python `0/0/0`, `07f8cfbaa76b7699`):** exact-Q/integer verification.
