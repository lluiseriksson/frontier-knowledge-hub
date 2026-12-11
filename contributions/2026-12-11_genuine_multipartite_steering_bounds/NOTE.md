# Exact Activation Boundaries and Robust Certification of Genuine Multipartite Steering (`arXiv:2612.17196`)

- **Cycle:** `#3566` | **Contrib:** `#27681` | **Sweep:** `#30917`
- **Opportunity ID:** `OPP-2026-12-11-30377`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_genuine_multipartite_steering_bounds.py`](./verify_genuine_multipartite_steering_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aba43311b2375c69a53258e0f0afeb35dc4a6ec1296d57b934b5e9aef0ccff3f`
- **Lean 4.36.0 Module:** [`GenuineMultipartiteSteeringBounds.lean`](./GenuineMultipartiteSteeringBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact GMS sharpness & 5-cycle visibility thresholds (eq:cut-rank, depolarized C_5): 2 * prod(eta_j^2) > 1 boundary (6/7 active vs 4/5 biseparable for k = 2), Pell convergent C_5 bound v*(6 - 2*sqrt(2)) > 2, and |L_4> Schmidt cut-rank asymmetry.

- Verified 3 exact-Q multipartite-steering suites confirming k-party sharpness dichotomy, 140/99 < sqrt(2) < 99/70 visibility proof, and L_4 cut ranks (2 vs 4)
- Formalized 20 Init-only Lean 4.36.0 theorems including sharpness_active_two_6_over_7, five_cycle_visibility_pass_7_10, and pauli_effect_trace_sum_unity (ALL_ZERO_BAD)
