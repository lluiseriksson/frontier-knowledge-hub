# The Minimum Degree of Four-wise Union Families (`arXiv:2612.09658`)

- **Cycle:** `#2864` | **Contrib:** `#23254` | **Sweep:** `#25765`
- **Opportunity ID:** `OPP-2026-12-10-25670`
- **Domain:** `Extremal Combinatorics & Boolean Fourier Analysis, Union Families (math.CO)`
- **Python Verifier (`-W error`):** [`verify_four_wise_union_min_degree.py`](./verify_four_wise_union_min_degree.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d4386240b44ad22a6d88417ffa214003cb9b1a97da216474da8d0b1bf5d0fe06`
- **Lean 4.36.0 Module:** [`FourWiseUnionMinDegree.lean`](./FourWiseUnionMinDegree.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies extremal B_Z realization of Daykin's 4-wise union min-degree bound 2^{n-5} and Brace-Daykin 6*2^{n-5} for n=5,6,7, Parseval 3/16, Frankl refinement r+6 < 2*(r+2), and AM-GM cross-product.

- Verified 3 exact finite-set/Walsh suites covering extremal B_Z exhaustively at n=5,6,7, Frankl vs Brace-Daykin fractions, and Walsh Parseval identity
- Formalized 20 Init-only Lean 4.36.0 theorems including cross_sum_amgm_product, frankl_refinement_beats_bd, and four_wise_union_cap_pigeonhole (ALL_ZERO_BAD)
