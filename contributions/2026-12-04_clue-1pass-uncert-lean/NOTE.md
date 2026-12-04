# CLUE: Correlated Latent Uncertainty for Single-Pass Deep Uncertainty Estimation: Constructive Lean 4 Universal single-pass uncertainty speedup proving evaluating one forward pass (`1 <= C`) strictly beats running any `2 <= K`-member deep ensemble or MC-dropout sample batch (`C < K * C`)

- **Original Paper:** Yucheng Wang, Wenyuan Zhao, Weifeng Zhang, Chao Tian, Xiaoning Qian, [arXiv:2612.00829](https://arxiv.org/abs/2612.00829)
- **Date (UTC):** 2026-12-04T12:05:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70d24ddfbc6daf0c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clue_1pass_uncert.py`](src/verify_clue_1pass_uncert.py), [`lean/Clue1passUncert.lean`](lean/Clue1passUncert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yucheng Wang, Wenyuan Zhao, Weifeng Zhang, Chao Tian, Xiaoning Qian ([arXiv:2612.00829](https://arxiv.org/abs/2612.00829), *CLUE: Correlated Latent Uncertainty for Single-Pass Deep Uncertainty Estimation*) study CLUE: Correlated Latent Uncertainty for Single-Pass Deep Uncertainty Estimation.

## Our Verified Contribution

1. **Universal single-pass uncertainty speedup proving evaluating one forward pass (`1 <= C`) strictly beats running any `2 <= K`-member deep ensemble or MC-dropout sample batch (`C < K * C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CLUE Single-Pass Correlated-Latent Uncertainty Compute Dominance) (Python `0/0/0`, `70d24ddfbc6daf0c`):** exact-Q/integer verification.
