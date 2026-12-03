# Common Zeros of Real-Rooted Exponential Sums via Lee-Yang Polynomials: Constructive Lean 4 Dimension Threshold, 2-Term Wronskian Exclusion & Palindromic Reciprocity

- **Original Paper:** Zhi-Tao Wen & Qing-Ye Yao, [arXiv:2612.03026](https://arxiv.org/abs/2612.03026)
- **Date (UTC):** 2026-12-03T03:40:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`163f1e40de941b8f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_lee_yang_exponential_sums.py`](src/verify_lee_yang_exponential_sums.py), [`lean/LeeYangExponentialSums.lean`](lean/LeeYangExponentialSums.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhi-Tao Wen and Qing-Ye Yao ([arXiv:2612.03026](https://arxiv.org/abs/2612.03026), *On common zeros of real-rooted exponential sums via Lee--Yang polynomials*) apply multivariate Lee-Yang polynomial theory to bound common zeros of real-rooted exponential sums `f(z) = sum_{j=1}^m c_j e^{w_j z}`, obtaining an explicit Q-linear frequency-difference dimension criterion `m < 2d + 1`.

## Our Verified Contribution

1. **Wen-Yao Dimension Threshold `m < 2d + 1`, 2-Term Exponential-Sum Wronskian Exclusion & Palindromic Reciprocity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact equivalence `m < 2*d + 1 <-> m <= 2*d` AND unconditional satisfaction `m < 2*(m - 1) + 1` for EVERY `m >= 2` whenever frequency differences are `Q`-linearly independent (`d = m - 1`); (b) exact 2-term exponential-sum non-degeneracy: `c1*E1 + c2*E2 = 0` and `c1*w1*E1 + c2*w2*E2 = 0` with `c1, c2, E1, E2 != 0` and `w1 != w2` is impossible via exact Vandermonde elimination `(w2 - w1)*(c2*E2) = 0`; and (c) exact degree-4 Lee-Yang palindromic reciprocity `r^4 * P(1/r) = P(r)` certifying unit-circle `r <-> 1/r` root symmetry.
2. **252-Case Threshold, Wronskian & Lee-Yang Palindromic Audit (Python `0/0/0`):** Audits `190` `(m, d)` Wen-Yao dimension-threshold pairs, `27` 2-term Vandermonde/Wronskian exclusions, and `35` degree-2..6 Lee-Yang palindromic reciprocity identities.
