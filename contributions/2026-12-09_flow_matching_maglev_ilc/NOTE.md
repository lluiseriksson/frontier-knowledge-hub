# Learning Feedforward Actions with Flow Matching for Remote Magnetic Levitation (`arXiv:2612.09942`)

- **Cycle:** `#2765` | **Contrib:** `#22785` | **Sweep:** `#25221`
- **Opportunity ID:** `OPP-2026-12-09-25126`
- **Domain:** `Robotics & Control, Flow Matching Magnetic Levitation (cs.RO, eess.SY)`
- **Python Verifier (`-W error`):** [`verify_flow_matching_maglev.py`](./verify_flow_matching_maglev.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=edc51b5534c1f75052c17e2b900713a3a7f47e89024becf196e60f4373bebf66`
- **Lean 4.36.0 Module:** [`lean/FlowMatchingMaglevILC.lean`](./lean/FlowMatchingMaglevILC.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quadratic maglev reference arc peak (9/10), ILC proximal objective descent (1 < 59/32), and conditional flow variance decay (9/4 -> 0).

- Verified 3 exact-Q suites over symmetric maglev arcs (peak 9/10), quadratic ILC costs (1 < 59/32), and (1-kappa)^2 sigma^2 variance decay
- Formalized 20 Init-only Lean 4.36.0 theorems including peakSlack4_eq_square, archShape_max_bound, and flowVarCleared_antitone (ALL_ZERO_BAD)
