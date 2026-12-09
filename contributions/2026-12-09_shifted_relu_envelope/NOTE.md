# Activation Functions and Normalization in Deep Continual Learning (`arXiv:2612.10707`)

- **Cycle:** `#2468` | **Contrib:** `#20973` | **Sweep:** `#23144`
- **Opportunity ID:** `OPP-2026-12-09-22670`
- **Domain:** `Deep Continual Learning Shifted ReLU Activations (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_shifted_relu_envelope.py`](./verify_shifted_relu_envelope.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=56ca078ae008354d22f422eb3bf5c7f2e774c87508582b4d9c25faf70ff8be89`
- **Lean 4.36.0 Module:** [`lean/ShiftedReluEnvelope.lean`](./lean/ShiftedReluEnvelope.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact shifted activation identities ReLU-XY(x) = ReLU-X(x)-1 = ReLU-Y(x+1), pointwise unit separation bands, and monotonicity.

- Verified 3 exact-Q shifted ReLU ordering/separation bands, piecewise-linear knot continuity, and truncation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including relu_xy_eq_relu_x_sub_one, relu_y_le_xy, and shift_envelope_monotone (ALL_ZERO_BAD)
