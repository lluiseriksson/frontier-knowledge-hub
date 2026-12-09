# Secure Cyber-Physical Systems against Intent-Inference Attacks (`arXiv:2612.10617`)

- **Cycle:** `#2513` | **Contrib:** `#21018` | **Sweep:** `#23189`
- **Opportunity ID:** `OPP-2026-12-09-22715`
- **Domain:** `Cyber-Physical Systems, DARE Fixed Points & Gain Mixture Identifiability (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_lqr_dare_intent_identifiability.py`](./verify_lqr_dare_intent_identifiability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=244db165928396440459612052e7d8bdcd1d3487fa3d602187004b0ca5d34fa3`
- **Lean 4.36.0 Module:** [`lean/LqrDareIntentIdentifiability.lean`](./lean/LqrDareIntentIdentifiability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rational scalar DARE fixed point P = 1, K* = 1/2, trace-simplex constraint tr(Q)+tr(R)=1, and gain-mixture separation c > 2*gamma.

- Verified 3 exact-Q DARE Riccati fixed-point, cost-matrix trace simplex, and gain-mixture separation margin checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dare_schur_identity, closed_loop_deadbeat, and stage_cost_nonneg (ALL_ZERO_BAD)
