# High-dimensional heterogeneous factor-augmented generalized linear regression models for multi-view data: Constructive Lean 4 Universal Latent-Factor Rank Decomposition proving positive shared cross-view factors `1 <= rSh` and view-specific factors `1 <= rInd` yield strictly larger combined factor space `rSh < rSh + rInd ∧ rInd < rSh + rInd` with exact view-specific complement `(rSh + rInd) - rSh = rInd`.

- **Original Paper:** Tianmei Niu, Shan Luo, [arXiv:2612.05216](https://arxiv.org/abs/2612.05216)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7826fe5f0af4c21`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mv_faglm_hd.py`](src/verify_mv_faglm_hd.py), [`lean/MvFaglmHd.lean`](lean/MvFaglmHd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianmei Niu, Shan Luo ([arXiv:2612.05216](https://arxiv.org/abs/2612.05216), *High-dimensional heterogeneous factor-augmented generalized linear regression models for multi-view data*) study High-dimensional heterogeneous factor-augmented generalized linear regression models for multi-view data.

## Our Verified Contribution

1. **Universal Latent-Factor Rank Decomposition proving positive shared cross-view factors `1 <= rSh` and view-specific factors `1 <= rInd` yield strictly larger combined factor space `rSh < rSh + rInd ∧ rInd < rSh + rInd` with exact view-specific complement `(rSh + rInd) - rSh = rInd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-View Factor-Augmented GLM Shared-Plus-Individual Latent Rank Identity) (Python `0/0/0`, `a7826fe5f0af4c21`):** exact-Q/integer verification.
