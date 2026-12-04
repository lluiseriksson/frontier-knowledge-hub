# Gaussian Mixture Models on SE(2): A Method for Sparsifying Position-Orientation Data: Constructive Lean 4 Universal GMM-Merge Probability-Mass Conservation proving merging two SE(2) Gaussian components of weights `w1`, `w2` into a single component `w1 + w2` alongside remaining mass `wRest` (`w1 + w2 + wRest = W`) strictly preserves total mixture weight `(w1 + w2) + wRest = W`

- **Original Paper:** Remco Duits, Finn Sherry, Leanne Vis, Luis Zavala-Mandragon, [arXiv:2612.05485](https://arxiv.org/abs/2612.05485)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e508a3034489e4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_se2_gmm_sparse.py`](src/verify_se2_gmm_sparse.py), [`lean/Se2GmmSparse.lean`](lean/Se2GmmSparse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Remco Duits, Finn Sherry, Leanne Vis, Luis Zavala-Mandragon ([arXiv:2612.05485](https://arxiv.org/abs/2612.05485), *Gaussian Mixture Models on SE(2): A Method for Sparsifying Position-Orientation Data*) study Gaussian Mixture Models on SE(2): A Method for Sparsifying Position-Orientation Data.

## Our Verified Contribution

1. **Universal GMM-Merge Probability-Mass Conservation proving merging two SE(2) Gaussian components of weights `w1`, `w2` into a single component `w1 + w2` alongside remaining mass `wRest` (`w1 + w2 + wRest = W`) strictly preserves total mixture weight `(w1 + w2) + wRest = W` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SE(2) Position-Orientation GMM Sparsification Component-Reduction & Mass Conservation) (Python `0/0/0`, `6e508a3034489e4b`):** exact-Q/integer verification.
