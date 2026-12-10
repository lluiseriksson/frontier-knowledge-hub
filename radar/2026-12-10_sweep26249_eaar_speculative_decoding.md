# Sweep #26249 — EAAR: Reliability-Controlled Verification for Visual Autoregressive Speculative Decoding (`arXiv:2612.09566`, Cycle #2903)

- **Date:** 2026-12-10
- **Paper:** *EAAR: Reliability-Controlled Verification for Visual Autoregressive Speculative Decoding*, `arXiv:2612.09566` (`Artificial Intelligence & Speculative Decoding (cs.AI)`)
- **Contribution:** [#23668 — `contributions/2026-12-10_eaar_speculative_decoding/NOTE.md`](../contributions/2026-12-10_eaar_speculative_decoding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26154` | **Verifier SHA-256:** `96d556b73cd054a12083e945bd308e15518bf3cb32a44fe6684cf7294f981d8d`
- **Verification:** **CLEAN PASS** — `python -W error verify_eaar_speculative.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EAARSpeculativeDecoding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 1 <= K_j <= K_max monotonicity across entropy grid h_j, NFE compression bounds, and local-support probability gates
- Formalized 20 Init-only Lean 4.36.0 theorems including k_budget_bounded_by_kmax, mass_gate_monotone_in_entropy, and binary_accept_flag_idempotent (ALL_ZERO_BAD)
