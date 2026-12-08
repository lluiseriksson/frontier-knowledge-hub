# Adaptive Accuracy-Driven Parameter Selection for the Ozaki-II Scheme and Its Application to Block LU Factorization (`arXiv:2612.11504`)

- **Cycle:** `#1799` | **Contrib:** `#18310` | **Sweep:** `#19806`
- **Opportunity ID:** `OPP-2026-12-08-19836`
- **Domain:** `Numerical Linear Algebra (math.NA, cs.MS)`
- **Python Verifier (`-W error`):** [`verify_adaptive_ozaki2_block_lu.py`](./verify_adaptive_ozaki2_block_lu.py) — `CHECKS=407`, `OVERALL: ALL PASS`, `CERT_SHA256=5eb87d3bfd8f635a2f0c50149e7d057ee558d0c8d7098d3736e182131dc83fa1`
- **Lean 4.36.0 Module:** [`lean/AdaptiveOzaki2BlockLu.lean`](./lean/AdaptiveOzaki2BlockLu.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives tight bit-budget and CRT modulus-count gaps 0 <= M^*_{scalar} - M^*_{entry} <= 3 and 0 <= N^*_{scalar} - N^*_{entry} <= 1 for adaptive Ozaki-II GEMM and block LU.

- Verified exact multi-prime CRT GEMM reconstruction over {3,5,7,11} and {5,7,11,13,17} plus exhaustive bit/modulus gap inequalities across [4, 24]^2 pairs
- Formalized 20 Init-only Lean 4.36.0 theorems for componentwise-to-scalar +3 bit shift feasibility, p >= 2^3 modulus coverage, and CRT pool range bounds (ALL_ZERO_BAD)
