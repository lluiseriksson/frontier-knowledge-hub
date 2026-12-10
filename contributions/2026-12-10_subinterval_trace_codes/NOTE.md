# Spectrally Optimized Subinterval Trace Codes (`arXiv:2612.08923`)

- **Cycle:** `#3148` | **Contrib:** `#25038` | **Sweep:** `#27829`
- **Opportunity ID:** `OPP-2026-12-10-27734`
- **Domain:** `Information Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_subinterval_trace_codes.py`](./verify_subinterval_trace_codes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=73fc72020bbc320f930d10e01a27c2d60cccb522424bdcc2baba4d582015c5da`
- **Lean 4.36.0 Module:** [`SubintervalTraceCodes.lean`](./SubintervalTraceCodes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact subinterval enumeration N_t(M,k) = C(k-1,t-1)*C(M-k+1,t) prop:count/eq:count, Z_N cyclotomic coset partition eq:cyc, and balanced F_2-linear trace map over GF(2^4) eq:trace.

- Verified 3 exact coding-theory suites confirming exhaustive N_t(M,k) subset counts, disjoint Z_7/Z_15/Z_31 cyclotomic cosets, and balanced 8/8 GF(16) binary trace
- Formalized 20 Init-only Lean 4.36.0 theorems including disjoint_subinterval_gap, trace_half_space_split, and subinterval_length_pos (ALL_ZERO_BAD)
