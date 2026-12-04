# Model Predictive Control with Spatial Semantic Pointers: Constructive Lean 4 Universal receding-horizon conservation proving executing `hExec <= H` planned SSP-MPC steps leaves exact `H - hExec` remaining steps summing back to `H`

- **Original Paper:** Jens Egholm Pedersen, Graeme Damberger, Chris Eliasmith, Peter Michael Furlong, [arXiv:2612.02137](https://arxiv.org/abs/2612.02137)
- **Date (UTC):** 2026-12-04T07:16:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83c222c6b4be79ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mpc_ssp_ctrl.py`](src/verify_mpc_ssp_ctrl.py), [`lean/MpcSspCtrl.lean`](lean/MpcSspCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jens Egholm Pedersen, Graeme Damberger, Chris Eliasmith, Peter Michael Furlong ([arXiv:2612.02137](https://arxiv.org/abs/2612.02137), *Model Predictive Control with Spatial Semantic Pointers*) study Model Predictive Control with Spatial Semantic Pointers.

## Our Verified Contribution

1. **Universal receding-horizon conservation proving executing `hExec <= H` planned SSP-MPC steps leaves exact `H - hExec` remaining steps summing back to `H` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spatial-Semantic-Pointer Model-Predictive-Control Receding-Horizon Conservation) (Python `0/0/0`, `83c222c6b4be79ec`):** exact-Q/integer verification.
