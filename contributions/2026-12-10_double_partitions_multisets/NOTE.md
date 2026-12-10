# Multisets of partitions, or, double partitions (`arXiv:2612.09320`)

- **Cycle:** `#3007` | **Contrib:** `#24522` | **Sweep:** `#27243`
- **Opportunity ID:** `OPP-2026-12-10-27148`
- **Domain:** `Combinatorics & Integer Partitions (math.CO)`
- **Python Verifier (`-W error`):** [`verify_double_partitions.py`](./verify_double_partitions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=84db46dc84ea7d97f6405a4021c3d979c5af48e7e4365e26a6c5155c5c1f3108`
- **Lean 4.36.0 Module:** [`DoublePartitionsMultisets.lean`](./DoublePartitionsMultisets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Burnside/Polya double-partition and 3-multipartition generating identities up_2(n) and up_3(n) eq:genfn vs exhaustive multiset enumeration for n=0..8, plus S_3 cycle index weights and mex parity splits.

- Verified 3 exact combinatorial suites matching Burnside cycle-index formulas (1/2)*(f_1^-2 + f_2^-1) and (1/6)*... against exhaustive enumerations
- Formalized 20 Init-only Lean 4.36.0 theorems including unordered_pair_double_count, burnside_s3_divisible_ident, and mex_parity_split (ALL_ZERO_BAD)
