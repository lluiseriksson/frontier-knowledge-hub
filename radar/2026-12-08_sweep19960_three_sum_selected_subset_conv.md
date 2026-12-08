# Sweep #19960 — 3SUM in O(n^{1.921}) Time via Selected-Entries Subset Convolution (`arXiv:2612.10907`, Cycle #1953)

- **Date:** 2026-12-08
- **Paper:** *3SUM in O(n^{1.921}) Time via Selected-Entries Subset Convolution*, `arXiv:2612.10907` (`Data Structures & Algorithms (cs.DS)`)
- **Contribution:** [#18464 — `contributions/2026-12-08_three_sum_selected_subset_conv/NOTE.md`](../contributions/2026-12-08_three_sum_selected_subset_conv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19990` | **Verifier SHA-256:** `0d2baf8769ee953fdfee339c49cbf2acd5047ff5dad8349159bd1ccec56d687d`
- **Verification:** **CLEAN PASS** — `python -W error verify_three_sum_selected_subset_conv.py` -> `CHECKS=1917`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThreeSumSelectedSubsetConv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 1,917 exact-Q selected-entries subset convolutions, F_p pairwise uniformity + 3-point collision bounds <= 1/(p^2(p-1)), and binary-trial probabilities
- Formalized 20 Init-only Lean 4.36.0 theorems including threeSum_shift, affine_hash_diff_congruence, and prime_triple_denom_pos (ALL_ZERO_BAD)
