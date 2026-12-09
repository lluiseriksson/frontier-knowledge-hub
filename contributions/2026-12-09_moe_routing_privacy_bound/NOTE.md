# The Price of Hiding the Route: Lower Bounds and Mechanisms for Routing Privacy in Mixture-of-Experts Inference (`arXiv:2612.10721`)

- **Cycle:** `#2459` | **Contrib:** `#20964` | **Sweep:** `#23135`
- **Opportunity ID:** `OPP-2026-12-09-22661`
- **Domain:** `Cryptographic Routing Privacy in Mixture-of-Experts Inference (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_moe_routing_privacy_bound.py`](./verify_moe_routing_privacy_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cd5e63f9a6a8e93f1f0b5d684f581a2658ee673e97a2779d72c176ca92cb13f6`
- **Lean 4.36.0 Module:** [`lean/MoeRoutingPrivacyBound.lean`](./lean/MoeRoutingPrivacyBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact hypergeometric routing TV-distance 1 - C(E-k-r,m-k-r)/C(E-k,m-k), decoy size monotonicity, and ideal-real hybrid advantage bound.

- Verified 3 exact-Q hypergeometric TV-distance boundary/monotonicity and ideal-real PRF+CR simulator advantage checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ideal_real_lower, ideal_real_abs_sq, and tv_monotone_discrepancy (ALL_ZERO_BAD)
