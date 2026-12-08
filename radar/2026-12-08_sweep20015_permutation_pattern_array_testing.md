# Sweep #20015 — Testing Permutation Pattern Properties on Arrays with Few Distinct Values (`arXiv:2612.11639`, Cycle #2008)

- **Date:** 2026-12-08
- **Paper:** *Testing Permutation Pattern Properties on Arrays with Few Distinct Values*, `arXiv:2612.11639` (`Property Testing & Permutation Combinatorics (cs.DS)`)
- **Contribution:** [#18519 — `contributions/2026-12-08_permutation_pattern_array_testing/NOTE.md`](../contributions/2026-12-08_permutation_pattern_array_testing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20045` | **Verifier SHA-256:** `45a25c5a1c729bc72f8208fe074b8ec318be70d4d1eebf7cdd7e7799ddd8834c`
- **Verification:** **CLEAN PASS** — `python -W error verify_permutation_pattern_array_testing.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PermutationPatternArrayTesting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact combinatorial checks across all 2^6 binary arrays, disjoint 3-descending witnesses, and order-isomorphic affine scalings
- Formalized 20 Init-only Lean 4.36.0 theorems including orderScale_strict_mono, isDecTriple_scale_invariant, and binary_alphabet_no_decTriple (ALL_ZERO_BAD)
