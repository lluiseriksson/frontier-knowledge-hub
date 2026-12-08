# Sweep #18765 — Scaled Multichain Bijection, Kreweras s-Catalan Determinant & nu-Downward Parking Functions (`arXiv:2612.10934`, Cycle #1648)

- **Date:** 2026-12-08
- **Paper:** *s-noncrossing partitions*, `arXiv:2612.10934` (`Algebraic Combinatorics, Poset Enumeration & Coxeter/Parking Bijections (math.CO)`)
- **Contribution:** [#17498 — `contributions/2026-12-08_s_noncrossing_partitions_parking/NOTE.md`](../contributions/2026-12-08_s_noncrossing_partitions_parking/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18795` | **Lemma ID:** `LEM-2026-12-08-333317007`
- **Verification:** **CLEAN PASS** — python -W error verify_s_noncrossing_partitions_parking.py -> CHECKS=31/31, OVERALL: ALL PASS; lean -DwarningAsError=true SNoncrossingPartitionsParking.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `287d62dc38aaa7f29f11d4489a3818cc17f73d4ba8d68e37e7c1ea1823f0141c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Fraction Bareiss evaluation of Kreweras determinant formula matching classical Catalan C_n (n<=7) and Fuss-Catalan (m<=4, n<=5) numbers identically
Exhaustive First-Column-Property noncrossing poset enumeration confirming Theorem 1 scaled k-multichain bijection (#2-multichains(1,2,1) = 18 = #NC(2,4,2) and s=(2,1), (1,1,1), (2,2))
Exact poset Mobius inversion & saturated maximal-chain DP verifying Theorem 2 on s=(1,2,1) (Mobius top sum = +3, maximal chains = 5 = 2+2+1 nu^downarrow-parking functions) and NC_4 (mu=-5, chains=16)
