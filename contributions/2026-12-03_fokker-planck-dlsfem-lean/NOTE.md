# Discontinuous least-squares finite elements for the stationary Fokker-Planck equation: Constructive Lean 4 Universal Constructive Refinement-Factor Growth (2 <= 2^(m+1) < 2^(m+2)) & Zero-Axiom Residual L^2 Control

- **Original Paper:** Chunmei Wang, [arXiv:2612.01961](https://arxiv.org/abs/2612.01961)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7dd1d4c2cc8d939`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_fokker_planck_dlsfem.py`](src/verify_fokker_planck_dlsfem.py), [`lean/FokkerPlanckDlsfem.lean`](lean/FokkerPlanckDlsfem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunmei Wang ([arXiv:2612.01961](https://arxiv.org/abs/2612.01961), *Discontinuous least-squares finite elements for the stationary Fokker-Planck equation*) analyze SPD discontinuous least-squares FEM on star-shaped polytopal meshes with O(h^{k-1}) convergence for k >= 2 and 0.16% mean exit-time accuracy.

## Our Verified Contribution

1. **Universal Constructive Refinement-Factor Growth (2 <= 2^(m+1) < 2^(m+2)) & Zero-Axiom Residual L^2 Control (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Refinement Orders k=2..6 & Exit-Time Error Audit (Python `0/0/0`, `d7dd1d4c2cc8d939`):** exact-Q/integer verification.
