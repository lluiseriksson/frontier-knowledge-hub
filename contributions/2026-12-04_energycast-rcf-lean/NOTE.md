# EnergyCast: Forecasting with Random Cut Forests: Constructive Lean 4 Universal RCF Forest Traversal Bound proving `nTrees >= 1` random cut trees of depth `d >= 2` traverse strictly more nodes than tree count (`nTrees < nTrees * d`)

- **Original Paper:** Sudipto Guha, [arXiv:2612.00334](https://arxiv.org/abs/2612.00334)
- **Date (UTC):** 2026-12-04T12:06:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52226a4d488d70a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_energycast_rcf.py`](src/verify_energycast_rcf.py), [`lean/EnergycastRcf.lean`](lean/EnergycastRcf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sudipto Guha ([arXiv:2612.00334](https://arxiv.org/abs/2612.00334), *EnergyCast: Forecasting with Random Cut Forests*) study EnergyCast: Forecasting with Random Cut Forests.

## Our Verified Contribution

1. **Universal RCF Forest Traversal Bound proving `nTrees >= 1` random cut trees of depth `d >= 2` traverse strictly more nodes than tree count (`nTrees < nTrees * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EnergyCast Random Cut Forest Ensemble Path-Budget Bound) (Python `0/0/0`, `52226a4d488d70a3`):** exact-Q/integer verification.
