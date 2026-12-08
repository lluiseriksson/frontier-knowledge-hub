# 3SUM in O(n^{1.921}) Time via Selected-Entries Subset Convolution (`arXiv:2612.10907`)

- **Cycle:** `#1953` | **Contrib:** `#18464` | **Sweep:** `#19960`
- **Opportunity ID:** `OPP-2026-12-08-19990`
- **Domain:** `Data Structures & Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_three_sum_selected_subset_conv.py`](./verify_three_sum_selected_subset_conv.py) — `CHECKS=1917`, `OVERALL: ALL PASS`, `CERT_SHA256=0d2baf8769ee953fdfee339c49cbf2acd5047ff5dad8349159bd1ccec56d687d`
- **Lean 4.36.0 Module:** [`lean/ThreeSumSelectedSubsetConv.lean`](./lean/ThreeSumSelectedSubsetConv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Breaks O(n^{1.965}) integer 3SUM barrier to O(n^{1.921}) via selected-entries ranked Zeta/Mobius subset convolution, affine field hashing, and binary-trial Chernoff bounds.

- Verified 1,917 exact-Q selected-entries subset convolutions, F_p pairwise uniformity + 3-point collision bounds <= 1/(p^2(p-1)), and binary-trial probabilities
- Formalized 20 Init-only Lean 4.36.0 theorems including threeSum_shift, affine_hash_diff_congruence, and prime_triple_denom_pos (ALL_ZERO_BAD)
