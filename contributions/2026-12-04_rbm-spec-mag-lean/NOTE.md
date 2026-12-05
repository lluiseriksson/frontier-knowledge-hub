# Data-driven assessment of spectral modes in restricted Boltzmann machines for magnetization reconstruction: Constructive Lean 4 Universal RBM SVD-Mode Partition proving total singular modes `tot` of an RBM weight matrix split into magnetization-encoding outlier modes `1 <= nDom` and Marchenko-Pastur noise bulk `nBlk` (`nDom + nBlk = tot`) satisfies `nBlk < tot` and `tot - nDom = nBlk`.

- **Original Paper:** Diego García Venegas, Joaquín Peralta, Claudia Loyola et al., [arXiv:2611.37433](https://arxiv.org/abs/2611.37433)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5093c7eb010318f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rbm_spec_mag.py`](src/verify_rbm_spec_mag.py), [`lean/RbmSpecMag.lean`](lean/RbmSpecMag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Diego García Venegas, Joaquín Peralta, Claudia Loyola et al. ([arXiv:2611.37433](https://arxiv.org/abs/2611.37433), *Data-driven assessment of spectral modes in restricted Boltzmann machines for magnetization reconstruction*) study Data-driven assessment of spectral modes in restricted Boltzmann machines for magnetization reconstruction.

## Our Verified Contribution

1. **Universal RBM SVD-Mode Partition proving total singular modes `tot` of an RBM weight matrix split into magnetization-encoding outlier modes `1 <= nDom` and Marchenko-Pastur noise bulk `nBlk` (`nDom + nBlk = tot`) satisfies `nBlk < tot` and `tot - nDom = nBlk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Restricted-Boltzmann-Machine Weight-Matrix Dominant-vs-Bulk Spectral-Mode Split) (Python `0/0/0`, `5093c7eb010318f5`):** exact-Q/integer verification.
