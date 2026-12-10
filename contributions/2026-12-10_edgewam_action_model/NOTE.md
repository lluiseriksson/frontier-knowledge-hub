# EdgeWAM: An Efficient One-Step World Action Model for Low-Cost Edge Device Manipulation (`arXiv:2612.08581`)

- **Cycle:** `#3265` | **Contrib:** `#25520` | **Sweep:** `#28391`
- **Opportunity ID:** `OPP-2026-12-10-28296`
- **Domain:** `Robotics / Computer Vision (cs.RO; cs.CV)`
- **Python Verifier (`-W error`):** [`verify_edgewam_action_model.py`](./verify_edgewam_action_model.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e7a9d7b9cb23151edd521d2f757fec9938559f4a4dbe7bb93afac7bf8a00198`
- **Lean 4.36.0 Module:** [`EdgewamActionModel.lean`](./EdgewamActionModel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized joint-limit affine bijection q_j = q_min + ((a_j+1)/2)*(q_max-q_min) with L1 position error e_pos = 1/6, SO(3) chordal sin^2(theta/2) = 1/2 <= 1, and masked spatial loss L_spatial = 1/6 (eq:spatial_loss).

- Verified 3 exact-Q robot world-action suites confirming normalized joint bijections, exact 90-degree SO(3) chordal sin^2=1/2 bound, and masked pixel loss 1/6
- Formalized 20 Init-only Lean 4.36.0 theorems including action_affine_left_endpoint, action_affine_right_endpoint, and spatial_mask_error_nonneg (ALL_ZERO_BAD)
