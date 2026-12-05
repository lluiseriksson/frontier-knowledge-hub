# A general Bayesian two-stage rating system for inferring teams and individuals from paired comparisons: Constructive Lean 4 Universal Adding-One-Team Matchup Increment proving expanding a league from `n` to `n + 1` teams adds exactly `2 * n` doubled round-robin pairings `(n + 1) * n = n * (n - 1) + 2 * n` for `1 <= n`.

- **Original Paper:** Robert Hsuan-Fu Hua, Ruby Chiu-Hsing Weng, [arXiv:2612.04891](https://arxiv.org/abs/2612.04891)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb66957065553566`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bayes_2stg_rate.py`](src/verify_bayes_2stg_rate.py), [`lean/Bayes2stgRate.lean`](lean/Bayes2stgRate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Robert Hsuan-Fu Hua, Ruby Chiu-Hsing Weng ([arXiv:2612.04891](https://arxiv.org/abs/2612.04891), *A general Bayesian two-stage rating system for inferring teams and individuals from paired comparisons*) study A general Bayesian two-stage rating system for inferring teams and individuals from paired comparisons.

## Our Verified Contribution

1. **Universal Adding-One-Team Matchup Increment proving expanding a league from `n` to `n + 1` teams adds exactly `2 * n` doubled round-robin pairings `(n + 1) * n = n * (n - 1) + 2 * n` for `1 <= n`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Round-Robin Paired-Comparison Matchup Growth Identity) (Python `0/0/0`, `fb66957065553566`):** exact-Q/integer verification.
