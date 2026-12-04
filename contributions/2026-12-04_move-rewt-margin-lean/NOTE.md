# Move and Reweight: Robust Accuracy under Joint Distribution Shifts Reduces to Margins: Constructive Lean 4 Universal Joint-Shift Margin Robustness proving that if classifier margin `m` strictly exceeds adversary+shift budget `eps` (`eps < m`), residual robust margin `m - eps >= 1` remains strictly positive and increasing margin `m <= m'` monotonically lifts robust margin `m - eps <= m' - eps`

- **Original Paper:** Hon Ming Yam, Chun Pong Lau, [arXiv:2612.05369](https://arxiv.org/abs/2612.05369)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eefe61fc2f94902f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_move_rewt_margin.py`](src/verify_move_rewt_margin.py), [`lean/MoveRewtMargin.lean`](lean/MoveRewtMargin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hon Ming Yam, Chun Pong Lau ([arXiv:2612.05369](https://arxiv.org/abs/2612.05369), *Move and Reweight: Robust Accuracy under Joint Distribution Shifts Reduces to Margins*) study Move and Reweight: Robust Accuracy under Joint Distribution Shifts Reduces to Margins.

## Our Verified Contribution

1. **Universal Joint-Shift Margin Robustness proving that if classifier margin `m` strictly exceeds adversary+shift budget `eps` (`eps < m`), residual robust margin `m - eps >= 1` remains strictly positive and increasing margin `m <= m'` monotonically lifts robust margin `m - eps <= m' - eps` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Move-and-Reweight Joint Distribution-Shift Classification Margin Robustness Bound) (Python `0/0/0`, `eefe61fc2f94902f`):** exact-Q/integer verification.
