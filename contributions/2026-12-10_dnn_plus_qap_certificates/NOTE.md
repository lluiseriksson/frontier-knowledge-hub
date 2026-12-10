# An extended doubly nonnegative bound for the quadratic assignment problem (`arXiv:2612.09820`)

- **Cycle:** `#2828` | **Contrib:** `#23218` | **Sweep:** `#25729`
- **Opportunity ID:** `OPP-2026-12-10-25634`
- **Domain:** `Combinatorial Optimization & Semidefinite Programming, QAP DNN+ (math.OC)`
- **Python Verifier (`-W error`):** [`verify_dnn_plus_qap.py`](./verify_dnn_plus_qap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e6d70bba47406b0c7fb217c2fda4512910546f63310d26738cdf8b412926549e`
- **Lean 4.36.0 Module:** [`DnnPlusQAPCert.lean`](./DnnPlusQAPCert.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies any-iterate dual spectral certificate <L+Z,Y> - (m+1)*lam <= <L,Y>, regional triangle cuts T1<=0 and T2<=1 via exact {0,1}^3 polynomial factorizations, and strict DNN=9 vs DNN+=10 separation.

- Verified 3 exact-Q suites covering exhaustive {0,1}^3 triangle cut factorizations, fractional violation 3/2 > 1 lifting DNN gap 9 -> 10, dual certificates, and Hildreth step
- Formalized 20 Init-only Lean 4.36.0 theorems including dual_cert_cuts_valid, bit_t1_le_zero, bit_t2_le_one, and hamming_identity_square_on_bits (ALL_ZERO_BAD)
