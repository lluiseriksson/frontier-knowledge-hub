# Sweep #23135 — The Price of Hiding the Route: Lower Bounds and Mechanisms for Routing Privacy in Mixture-of-Experts Inference (`arXiv:2612.10721`, Cycle #2459)

- **Date:** 2026-12-09
- **Paper:** *The Price of Hiding the Route: Lower Bounds and Mechanisms for Routing Privacy in Mixture-of-Experts Inference*, `arXiv:2612.10721` (`Cryptographic Routing Privacy in Mixture-of-Experts Inference (cs.CR)`)
- **Contribution:** [#20964 — `contributions/2026-12-09_moe_routing_privacy_bound/NOTE.md`](../contributions/2026-12-09_moe_routing_privacy_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22661` | **Verifier SHA-256:** `cd5e63f9a6a8e93f1f0b5d684f581a2658ee673e97a2779d72c176ca92cb13f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_moe_routing_privacy_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MoeRoutingPrivacyBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hypergeometric TV-distance boundary/monotonicity and ideal-real PRF+CR simulator advantage checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ideal_real_lower, ideal_real_abs_sq, and tv_monotone_discrepancy (ALL_ZERO_BAD)
