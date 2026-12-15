# Momentum in large-batch training: Polyak enlarges the critical batch size, Nesterov improves data efficiency: Constructive Lean 4 Statistical Risk-Variance Decomposition

- **Original Paper:** Wang-Huang-Li et al., [arXiv:2609.02728](https://arxiv.org/abs/2609.02728)
- **Date (UTC):** 2026-12-15T14:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f967316412ebb0ce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_momentum_large_batch_train_02728.py`](src/verify_momentum_large_batch_train_02728.py), [`lean/MomentumLargeBatchTrain02728.lean`](lean/MomentumLargeBatchTrain02728.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wang-Huang-Li et al. ([arXiv:2609.02728](https://arxiv.org/abs/2609.02728), *Momentum in large-batch training: Polyak enlarges the critical batch size, Nesterov improves data efficiency*) present results in stat.ML.

## Our Verified Contribution

1. **Universal Statistical Risk-Variance Decomposition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f967316412ebb0ce`):** exact rational/integer verification.
