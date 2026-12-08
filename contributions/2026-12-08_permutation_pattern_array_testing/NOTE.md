# Testing Permutation Pattern Properties on Arrays with Few Distinct Values (`arXiv:2612.11639`)

- **Cycle:** `#2008` | **Contrib:** `#18519` | **Sweep:** `#20015`
- **Opportunity ID:** `OPP-2026-12-08-20045`
- **Domain:** `Property Testing & Permutation Combinatorics (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_permutation_pattern_array_testing.py`](./verify_permutation_pattern_array_testing.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=45a25c5a1c729bc72f8208fe074b8ec318be70d4d1eebf7cdd7e7799ddd8834c`
- **Lean 4.36.0 Module:** [`lean/PermutationPatternArrayTesting.lean`](./lean/PermutationPatternArrayTesting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves bounded-alphabet r < k pattern impossibility, greedy index-disjoint conflict Hamming distance lower bounds, and monotone affine invariance.

- Verified 8 exact combinatorial checks across all 2^6 binary arrays, disjoint 3-descending witnesses, and order-isomorphic affine scalings
- Formalized 20 Init-only Lean 4.36.0 theorems including orderScale_strict_mono, isDecTriple_scale_invariant, and binary_alphabet_no_decTriple (ALL_ZERO_BAD)
