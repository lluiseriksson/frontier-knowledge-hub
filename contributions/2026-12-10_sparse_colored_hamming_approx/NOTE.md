# Approximating Text-to-Pattern Hamming Distances via Sparse Colored Convolution (`arXiv:2612.08411`)

- **Cycle:** `#3325` | **Contrib:** `#25910` | **Sweep:** `#28896`
- **Opportunity ID:** `OPP-2026-12-10-28801`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_sparse_colored_hamming_approx.py`](./verify_sparse_colored_hamming_approx.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=11688d769c915d4940286fcdcc317db3c9536db1d916a078db975caaf3455b0f`
- **Lean 4.36.0 Module:** [`SparseColoredHammingApprox.lean`](./SparseColoredHammingApprox.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact shift Hamming distance match complement [2, 2, 4, 1, 3] (eq:distances, eq:identity), relative (1+eps) Hamming approximation guarantee (thm:all-shifts), and exact affine Bernoulli mask second moment 44/9 over all 16 masks (eq:affine-mask).

- Verified 3 exact-Q string-algorithms suites confirming shift match decomposition, (1+eps) sketching envelope, and exact Bernoulli mask expectation 44/9
- Formalized 20 Init-only Lean 4.36.0 theorems including hamming_match_complement, second_moment_decomposition_nonneg, and approx_sandwich_bound (ALL_ZERO_BAD)
