# A Simple Weighted Regression for Private Linear Contextual Bandits: Constructive Lean 4 Universal DP-Bandit Regret Decomposition proving positive differential-privacy noise overhead `rPriv >= 1` added to non-private regret `rStat + rPriv = rTot` yields `rStat < rTot`

- **Original Paper:** Xingyu Zhou, [arXiv:2612.04644](https://arxiv.org/abs/2612.04644)
- **Date (UTC):** 2026-12-04T18:58:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a3bacf13e3fa941d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_priv_lin_bandit.py`](src/verify_priv_lin_bandit.py), [`lean/PrivLinBandit.lean`](lean/PrivLinBandit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xingyu Zhou ([arXiv:2612.04644](https://arxiv.org/abs/2612.04644), *A Simple Weighted Regression for Private Linear Contextual Bandits*) study A Simple Weighted Regression for Private Linear Contextual Bandits.

## Our Verified Contribution

1. **Universal DP-Bandit Regret Decomposition proving positive differential-privacy noise overhead `rPriv >= 1` added to non-private regret `rStat + rPriv = rTot` yields `rStat < rTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Private Linear Contextual Bandit Privacy-Overhead Regret Decomposition) (Python `0/0/0`, `a3bacf13e3fa941d`):** exact-Q/integer verification.
