# Sweep #3418 — Model Predictive Control with Spatial Semantic Pointers: Constructive Lean 4 Universal receding-horizon conservation proving executing `hExec <= H` planned SSP-MPC steps leaves exact `H - hExec` remaining steps summing back to `H` (`arXiv:2612.02137`)

- **Date (UTC):** 2026-12-04T07:16:56Z
- **Original author(s):** Jens Egholm Pedersen, Graeme Damberger, Chris Eliasmith, Peter Michael Furlong ([arXiv:2612.02137](https://arxiv.org/abs/2612.02137))
- **Contribution:** `contributions/2026-12-03_mpc-ssp-ctrl-lean` (#3317)
- **Verification:** Python `0/0/0` (`83c222c6b4be79ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal receding-horizon conservation proving executing `hExec <= H` planned SSP-MPC steps leaves exact `H - hExec` remaining steps summing back to `H` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Spatial-Semantic-Pointer Model-Predictive-Control Receding-Horizon Conservation) (`0/0/0`):** exact arithmetic audit (`83c222c6b4be79ec`).
