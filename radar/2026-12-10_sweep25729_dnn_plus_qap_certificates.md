# Sweep #25729 — An extended doubly nonnegative bound for the quadratic assignment problem (`arXiv:2612.09820`, Cycle #2828)

- **Date:** 2026-12-10
- **Paper:** *An extended doubly nonnegative bound for the quadratic assignment problem*, `arXiv:2612.09820` (`Combinatorial Optimization & Semidefinite Programming, QAP DNN+ (math.OC)`)
- **Contribution:** [#23218 — `contributions/2026-12-10_dnn_plus_qap_certificates/NOTE.md`](../contributions/2026-12-10_dnn_plus_qap_certificates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25634` | **Verifier SHA-256:** `e6d70bba47406b0c7fb217c2fda4512910546f63310d26738cdf8b412926549e`
- **Verification:** **CLEAN PASS** — `python -W error verify_dnn_plus_qap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DnnPlusQAPCert.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering exhaustive {0,1}^3 triangle cut factorizations, fractional violation 3/2 > 1 lifting DNN gap 9 -> 10, dual certificates, and Hildreth step
- Formalized 20 Init-only Lean 4.36.0 theorems including dual_cert_cuts_valid, bit_t1_le_zero, bit_t2_le_one, and hamming_identity_square_on_bits (ALL_ZERO_BAD)
