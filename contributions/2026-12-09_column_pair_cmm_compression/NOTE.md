# Compression of Constant Matrix Multiplication with Column-Paired Common Subexpression-based Quantization (`arXiv:2612.10603`)

- **Cycle:** `#2518` | **Contrib:** `#21408` | **Sweep:** `#23639`
- **Opportunity ID:** `OPP-2026-12-09-23544`
- **Domain:** `Hardware Architecture, Column-Paired CMM Quantization & CSE (cs.AR, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_column_pair_cmm_compression.py`](./verify_column_pair_cmm_compression.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=88a89c87fcc69c88b63a068c1f1a49217409442075785e32f2b2607667f8c11d`
- **Lean 4.36.0 Module:** [`lean/ColumnPairCmmCompression.lean`](./lean/ColumnPairCmmCompression.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact column-paired compression ratio (M + cA + cR + 2)/(2M), L_1 quantization deviation sum, and Pythagorean pair-radius l_1 bound.

- Verified 3 exact-Q elementwise compression factorization, pair quantization L_1 error, and Euclidean pair-radius norm checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compression_num_factorization, pair_radius_sq_l1_bound, and add_tree_depth_bound (ALL_ZERO_BAD)
