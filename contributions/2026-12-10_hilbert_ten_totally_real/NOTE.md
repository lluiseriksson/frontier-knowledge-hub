# Hilbert's Tenth Problem Over Totally Real Number Fields (`arXiv:2612.08971`)

- **Cycle:** `#3131` | **Contrib:** `#25021` | **Sweep:** `#27812`
- **Opportunity ID:** `OPP-2026-12-10-27717`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_hilbert_ten_totally_real.py`](./verify_hilbert_ten_totally_real.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=791475d9f02f8f6e851ddfd92ab53984f2505f558b16ecc679889424d2ad26fc`
- **Lean 4.36.0 Module:** [`HilbertTenTotallyReal.lean`](./HilbertTenTotallyReal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Shimura-curve j-invariant squareclass identity 27j+16 = 16(X-1)(X+8)^2/(X-4)^3 eq:axis-squareclass, torsor order 144 = 6*|PGL_2(F_3)| lem:marked-datum, and Pell norm multiplicativity.

- Verified 3 exact-Q Shimura & Pell Diophantine suites confirming cleared j-invariant polynomial identity, level-3 marking torsor cardinality 144, and Z[sqrt(2)] norm conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including axis_squareclass_identity, pell_norm_multiplicative, and gl2_f3_mod_pm1_order (ALL_ZERO_BAD)
