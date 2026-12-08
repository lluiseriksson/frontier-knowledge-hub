# Sweep #18772 — Grozev Ordered Determinant Exchange, 2/3 Factorial Bound & IMO 2021 Refinement (`arXiv:2612.10695`, Cycle #1655)

- **Date:** 2026-12-08
- **Paper:** *Ordered Linear Dependence and Subset-Sum Rank*, `arXiv:2612.10695` (`Additive Combinatorics, Subset-Sum Representations & Binary Determinant Bounds (math.NT, math.CO)`)
- **Contribution:** [#17505 — `contributions/2026-12-08_ordered_dependence_subset_sum_rank/NOTE.md`](../contributions/2026-12-08_ordered_dependence_subset_sum_rank/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18802` | **Lemma ID:** `LEM-2026-12-08-333317014`
- **Verification:** **CLEAN PASS** — python -W error verify_ordered_dependence_subset_sum_rank.py -> CHECKS=120/120, OVERALL: ALL PASS; lean -DwarningAsError=true OrderedDependenceSubsetSumRank.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `08b0d53dac8c14c397ff0cb64a15a422abd5832f04f8fb71b584617dc0fbe155`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructive exact Q Bareiss implementation of Grozev's determinant-increasing basis exchange algorithm certifying |alpha_i| <= (Delta/delta)^{1/(N-d)} for ordered linear dependence
Verification of the Hadamard binary-matrix inequality 2^d |det B| <= (d+1)^{(d+1)/2} (sharp at d=3 with D_3 = 2) and Corollary cor:imo bound R_N(N) >= ceil(2N/3) across N = 2..15
Constructive Lean 4.36.0 proofs that N/2 <= (2N + 2)/3, 2a/(2a+1) beats Develin's 1/2 coefficient, and Moulton's negative-weight rank-4 cover {-5, 1, 7, 9}
