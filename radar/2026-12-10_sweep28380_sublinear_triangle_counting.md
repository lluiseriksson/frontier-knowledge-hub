# Sweep #28380 — Triangle Counting in Sublinear Settings (`arXiv:2612.08636`, Cycle #3254)

- **Date:** 2026-12-10
- **Paper:** *Triangle Counting in Sublinear Settings*, `arXiv:2612.08636` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#25509 — `contributions/2026-12-10_sublinear_triangle_counting/NOTE.md`](../contributions/2026-12-10_sublinear_triangle_counting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28285` | **Verifier SHA-256:** `427fb4b3b1f6e6e954300b4a9be9414149acd35732e026795311f95bff0e9bbd`
- **Verification:** **CLEAN PASS** — `python -W error verify_sublinear_triangle_counting.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SublinearTriangleCounting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial graph suites confirming 3t vertex/edge triangle incidence counting, unbiased uniform wedge sampling expectation, and degree-threshold triangle partitioning
- Formalized 20 Init-only Lean 4.36.0 theorems including incidence_sum_triple, wedge_indicator_zero_or_one, and triangle_partition_sum (ALL_ZERO_BAD)
