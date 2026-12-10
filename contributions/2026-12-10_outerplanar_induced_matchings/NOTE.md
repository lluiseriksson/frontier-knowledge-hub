# Quantitative Stability for Maximal Induced Matchings in Outerplanar Graphs (`arXiv:2612.09597`)

- **Cycle:** `#2888` | **Contrib:** `#23653` | **Sweep:** `#26234`
- **Opportunity ID:** `OPP-2026-12-10-26139`
- **Domain:** `Extremal Graph Theory & Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_outerplanar_matchings.py`](./verify_outerplanar_matchings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b12cbc40fae01ffbf36f8c9adf11ab8f4dc2d282a7d11cae4aa054e90677fb3e`
- **Lean 4.36.0 Module:** [`OuterplanarInducedMatchings.lean`](./OuterplanarInducedMatchings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Park extremal bound m(G)^5 <= 5^n (equality iff disjoint union of C_5), path maximal-induced-matching recurrence A_r = A_{r-3} + A_{r-4} + A_{r-5}, and quantitative stability at z_0 = 10001/10000.

- Verified 3 exact graph-enumeration and recurrence suites matching brute-force P_1..P_7 MIM counts, exact C_5 = 5 attainment, and A_r^5 < 5^{r+1} up to r=12
- Formalized 20 Init-only Lean 4.36.0 theorems including path_mim_12_eq_31, c5_disjoint_union_sharp, and path_mim_9_lt_pow5 (ALL_ZERO_BAD)
