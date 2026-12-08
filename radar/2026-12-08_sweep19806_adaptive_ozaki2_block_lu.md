# Sweep #19806 — Adaptive Accuracy-Driven Parameter Selection for the Ozaki-II Scheme and Its Application to Block LU Factorization (`arXiv:2612.11504`, Cycle #1799)

- **Date:** 2026-12-08
- **Paper:** *Adaptive Accuracy-Driven Parameter Selection for the Ozaki-II Scheme and Its Application to Block LU Factorization*, `arXiv:2612.11504` (`Numerical Linear Algebra (math.NA, cs.MS)`)
- **Contribution:** [#18310 — `contributions/2026-12-08_adaptive_ozaki2_block_lu/NOTE.md`](../contributions/2026-12-08_adaptive_ozaki2_block_lu/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19836` | **Verifier SHA-256:** `5eb87d3bfd8f635a2f0c50149e7d057ee558d0c8d7098d3736e182131dc83fa1`
- **Verification:** **CLEAN PASS** — `python -W error verify_adaptive_ozaki2_block_lu.py` -> `CHECKS=407`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdaptiveOzaki2BlockLu.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact multi-prime CRT GEMM reconstruction over {3,5,7,11} and {5,7,11,13,17} plus exhaustive bit/modulus gap inequalities across [4, 24]^2 pairs
- Formalized 20 Init-only Lean 4.36.0 theorems for componentwise-to-scalar +3 bit shift feasibility, p >= 2^3 modulus coverage, and CRT pool range bounds (ALL_ZERO_BAD)
