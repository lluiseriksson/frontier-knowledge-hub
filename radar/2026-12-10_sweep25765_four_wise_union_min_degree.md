# Sweep #25765 — The Minimum Degree of Four-wise Union Families (`arXiv:2612.09658`, Cycle #2864)

- **Date:** 2026-12-10
- **Paper:** *The Minimum Degree of Four-wise Union Families*, `arXiv:2612.09658` (`Extremal Combinatorics & Boolean Fourier Analysis, Union Families (math.CO)`)
- **Contribution:** [#23254 — `contributions/2026-12-10_four_wise_union_min_degree/NOTE.md`](../contributions/2026-12-10_four_wise_union_min_degree/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25670` | **Verifier SHA-256:** `d4386240b44ad22a6d88417ffa214003cb9b1a97da216474da8d0b1bf5d0fe06`
- **Verification:** **CLEAN PASS** — `python -W error verify_four_wise_union_min_degree.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FourWiseUnionMinDegree.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-set/Walsh suites covering extremal B_Z exhaustively at n=5,6,7, Frankl vs Brace-Daykin fractions, and Walsh Parseval identity
- Formalized 20 Init-only Lean 4.36.0 theorems including cross_sum_amgm_product, frankl_refinement_beats_bd, and four_wise_union_cap_pigeonhole (ALL_ZERO_BAD)
