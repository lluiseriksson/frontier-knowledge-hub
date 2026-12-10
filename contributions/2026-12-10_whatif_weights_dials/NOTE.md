# What-If Weights: Adapting a Frozen World Model to Physical Faults with a Few Dials (`arXiv:2612.08607`)

- **Cycle:** `#3258` | **Contrib:** `#25513` | **Sweep:** `#28384`
- **Opportunity ID:** `OPP-2026-12-10-28289`
- **Domain:** `Robotics / Vision / ML (cs.RO; cs.CV; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_whatif_weights_dials.py`](./verify_whatif_weights_dials.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2032c5b203724d25b78903b591308c895881c2be293e22b76e88dcc9ab7f39b8`
- **Lean 4.36.0 Module:** [`WhatifWeightsDials.lean`](./WhatifWeightsDials.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies affine dial adaptation W(c) = W_0 + sum c_i D_i (eq:wc), exact MAP normal equations solve c* = [19/23, 47/23] for SPD precision matrix det(Lambda) = 23 > 0 (eq:map, eq:precision), and strict quadratic convexity excess 29/18 > 0 (eq:cost).

- Verified 3 exact-Q physical fault adaptation suites confirming affine dial blending, SPD precision det=23 MAP inversion c*=[19/23, 47/23], and quadratic excess 29/18
- Formalized 20 Init-only Lean 4.36.0 theorems including prior_plus_data_spd_diag, map_objective_quadratic_excess, and precision_determinant_positive (ALL_ZERO_BAD)
