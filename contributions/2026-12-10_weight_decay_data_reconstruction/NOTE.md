# The Role of Weight Decay in Training Data Reconstruction from Feature-Learning Networks (`arXiv:2612.09583`)

- **Cycle:** `#2892` | **Contrib:** `#23657` | **Sweep:** `#26238`
- **Opportunity ID:** `OPP-2026-12-10-26143`
- **Domain:** `Machine Learning & Feature-Learning Theory (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_weight_decay_recon.py`](./verify_weight_decay_recon.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4bd90fbdf5eb4524e843c916dc52fd476072442cf2b22bd8fd5cbaa1b63e2e86`
- **Lean 4.36.0 Module:** [`WeightDecayDataRecon.lean`](./WeightDecayDataRecon.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact weight-decay stationary fixed-point equivalence u - ubar = grad G_mu(u), orthonormal subspace discrepancy Pythagorean split D_S(x) in [0, 1], and Wedin subspace acceptance margin eta + tau < gamma.

- Verified 3 exact-Q suites covering exact gradient-stationarity fixed points for polynomial activation, orthonormal 3-4-5 subspace discrepancy projections, and Wedin reconstruction margins
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_orthogonal_decomp, stat_equiv_grad_h, and wedin_eta_lt_gamma (ALL_ZERO_BAD)
