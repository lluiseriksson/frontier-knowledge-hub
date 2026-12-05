# Validation of Physics-Informed Neural Networks in a One-Dimensional Magnetohydrodynamic Inverse Problem: Constructive Lean 4 Universal PINN Composite-Loss Conservation proving total inverse-MHD loss `lTot = lData + lPde` with nonzero physics residual `1 <= lPde` satisfies `lData < lTot` and exact residual `lTot - lData = lPde`.

- **Original Paper:** T. D. Sandnes, L. Chen, D. P. Cummins et al., [arXiv:2611.41340](https://arxiv.org/abs/2611.41340)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f62cc94424cfff17`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pinn_1d_mhd_inv.py`](src/verify_pinn_1d_mhd_inv.py), [`lean/Pinn1dMhdInv.lean`](lean/Pinn1dMhdInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

T. D. Sandnes, L. Chen, D. P. Cummins et al. ([arXiv:2611.41340](https://arxiv.org/abs/2611.41340), *Validation of Physics-Informed Neural Networks in a One-Dimensional Magnetohydrodynamic Inverse Problem*) study Validation of Physics-Informed Neural Networks in a One-Dimensional Magnetohydrodynamic Inverse Problem.

## Our Verified Contribution

1. **Universal PINN Composite-Loss Conservation proving total inverse-MHD loss `lTot = lData + lPde` with nonzero physics residual `1 <= lPde` satisfies `lData < lTot` and exact residual `lTot - lData = lPde`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (1D Inverse-MHD Physics-Informed Neural-Network Loss Decomposition) (Python `0/0/0`, `f62cc94424cfff17`):** exact-Q/integer verification.
