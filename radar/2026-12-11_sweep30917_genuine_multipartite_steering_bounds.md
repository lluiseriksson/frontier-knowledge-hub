# Sweep #30917 — Exact Activation Boundaries and Robust Certification of Genuine Multipartite Steering (`arXiv:2612.17196`, Cycle #3566)

- **Date:** 2026-12-11
- **Paper:** *Exact Activation Boundaries and Robust Certification of Genuine Multipartite Steering*, `arXiv:2612.17196` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27681 — `contributions/2026-12-11_genuine_multipartite_steering_bounds/NOTE.md`](../contributions/2026-12-11_genuine_multipartite_steering_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30377` | **Verifier SHA-256:** `aba43311b2375c69a53258e0f0afeb35dc4a6ec1296d57b934b5e9aef0ccff3f`
- **Verification:** **CLEAN PASS** — `python -W error verify_genuine_multipartite_steering_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GenuineMultipartiteSteeringBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multipartite-steering suites confirming k-party sharpness dichotomy, 140/99 < sqrt(2) < 99/70 visibility proof, and L_4 cut ranks (2 vs 4)
- Formalized 20 Init-only Lean 4.36.0 theorems including sharpness_active_two_6_over_7, five_cycle_visibility_pass_7_10, and pauli_effect_trace_sum_unity (ALL_ZERO_BAD)
