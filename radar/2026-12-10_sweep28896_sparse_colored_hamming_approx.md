# Sweep #28896 — Approximating Text-to-Pattern Hamming Distances via Sparse Colored Convolution (`arXiv:2612.08411`, Cycle #3325)

- **Date:** 2026-12-10
- **Paper:** *Approximating Text-to-Pattern Hamming Distances via Sparse Colored Convolution*, `arXiv:2612.08411` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#25910 — `contributions/2026-12-10_sparse_colored_hamming_approx/NOTE.md`](../contributions/2026-12-10_sparse_colored_hamming_approx/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28801` | **Verifier SHA-256:** `11688d769c915d4940286fcdcc317db3c9536db1d916a078db975caaf3455b0f`
- **Verification:** **CLEAN PASS** — `python -W error verify_sparse_colored_hamming_approx.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SparseColoredHammingApprox.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q string-algorithms suites confirming shift match decomposition, (1+eps) sketching envelope, and exact Bernoulli mask expectation 44/9
- Formalized 20 Init-only Lean 4.36.0 theorems including hamming_match_complement, second_moment_decomposition_nonneg, and approx_sandwich_bound (ALL_ZERO_BAD)
