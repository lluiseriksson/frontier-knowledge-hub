# Cut-and-join equations for G(m,p,n) (`arXiv:2612.09822`)

- **Cycle:** `#2827` | **Contrib:** `#23217` | **Sweep:** `#25728`
- **Opportunity ID:** `OPP-2026-12-10-25633`
- **Domain:** `Algebraic Combinatorics & Reflection Groups, G(m,p,n) Hurwitz Numbers (math.CO)`
- **Python Verifier (`-W error`):** [`verify_cut_and_join_gmpn.py`](./verify_cut_and_join_gmpn.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f7d4ce63b6fec7f4429ad00ab491e8aeeb59c9f2507495cbaba5abe1dbab25c6`
- **Lean 4.36.0 Module:** [`CutAndJoinGmpn.lean`](./CutAndJoinGmpn.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies R-reflection count 2*|R|=m*n*(n-1), wreath-product cocycle associativity, Read splitting eigenspace equivalence p | k*d <=> p_k | d, and rescaled cut-and-join weights.

- Verified 3 exact-Q suites covering G(m,p,n) index and reflection enumeration, Read splitting divisor & eigenspace thresholds p_k, and wreath/rescaled CJ weights
- Formalized 20 Init-only Lean 4.36.0 theorems including reflection_count_even, cut_weight_rescaling, eigenspace_threshold_dvd, and read_split_dvd_bound (ALL_ZERO_BAD)
