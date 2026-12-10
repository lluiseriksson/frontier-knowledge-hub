# EAAR: Reliability-Controlled Verification for Visual Autoregressive Speculative Decoding (`arXiv:2612.09566`)

- **Cycle:** `#2903` | **Contrib:** `#23668` | **Sweep:** `#26249`
- **Opportunity ID:** `OPP-2026-12-10-26154`
- **Domain:** `Artificial Intelligence & Speculative Decoding (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_eaar_speculative.py`](./verify_eaar_speculative.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=96d556b73cd054a12083e945bd308e15518bf3cb32a44fe6684cf7294f981d8d`
- **Lean 4.36.0 Module:** [`EAARSpeculativeDecoding.lean`](./EAARSpeculativeDecoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies entropy-scheduled local-support neighborhood budget K_j = floor(1 + (K_max - 1)*h_j), step compression ratio T/NFE, mass threshold gating monotonicity, and draft-prefix commits.

- Verified 3 exact-Q suites covering 1 <= K_j <= K_max monotonicity across entropy grid h_j, NFE compression bounds, and local-support probability gates
- Formalized 20 Init-only Lean 4.36.0 theorems including k_budget_bounded_by_kmax, mass_gate_monotone_in_entropy, and binary_accept_flag_idempotent (ALL_ZERO_BAD)
