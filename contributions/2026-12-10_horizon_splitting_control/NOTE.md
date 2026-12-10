# Reducing the Sample Complexity of Sampling-based Control via Horizon Splitting (`arXiv:2612.09522`)

- **Cycle:** `#2925` | **Contrib:** `#23690` | **Sweep:** `#26271`
- **Opportunity ID:** `OPP-2026-12-10-26176`
- **Domain:** `Robotics & Control Theory (cs.RO; eess.SY)`
- **Python Verifier (`-W error`):** [`verify_horizon_splitting.py`](./verify_horizon_splitting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cf6ea1ec1c85dd89afc8031cf8d3b40bb37e0ffbfff2c2a63a11af61fdb46a6f`
- **Lean 4.36.0 Module:** [`HorizonSplittingControl.lean`](./HorizonSplittingControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies product box interval probabilities eq:interval-decomp and eq:product-equality, stage-wise failure bounds vs joint exponential collapse, LQR Bellman horizon splitting eq:approx-cost, and complement measure bounds lem:p-exists.

- Verified 3 exact-Q suites covering box product decomposition for T in {2,3,4}, Bellman cost telescoping across split segments, and complement measure decay (4/5)^t
- Formalized 20 Init-only Lean 4.36.0 theorems including product_box_le_stage, complement_measure_cap, and bellman_horizon_split_exact (ALL_ZERO_BAD)
