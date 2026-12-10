# Sweep #26238 — The Role of Weight Decay in Training Data Reconstruction from Feature-Learning Networks (`arXiv:2612.09583`, Cycle #2892)

- **Date:** 2026-12-10
- **Paper:** *The Role of Weight Decay in Training Data Reconstruction from Feature-Learning Networks*, `arXiv:2612.09583` (`Machine Learning & Feature-Learning Theory (cs.LG)`)
- **Contribution:** [#23657 — `contributions/2026-12-10_weight_decay_data_reconstruction/NOTE.md`](../contributions/2026-12-10_weight_decay_data_reconstruction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26143` | **Verifier SHA-256:** `4bd90fbdf5eb4524e843c916dc52fd476072442cf2b22bd8fd5cbaa1b63e2e86`
- **Verification:** **CLEAN PASS** — `python -W error verify_weight_decay_recon.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeightDecayDataRecon.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering exact gradient-stationarity fixed points for polynomial activation, orthonormal 3-4-5 subspace discrepancy projections, and Wedin reconstruction margins
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_orthogonal_decomp, stat_equiv_grad_h, and wedin_eta_lt_gamma (ALL_ZERO_BAD)
