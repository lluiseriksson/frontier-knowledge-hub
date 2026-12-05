# Cycle #478 — arXiv:2607.28574 (`Finite Pinwheel Covering`)

**Author:** Sotiris Kanellopoulos (NTUA / Archimedes, Athena Research Center)
**Source:** [arXiv:2607.28574](https://arxiv.org/abs/2607.28574) (`main.tex`)

## Key Findings & Independent Verification

1. **Exact Constructive Audit of `RN3DM -> 2-Visits Covering` Strong NP-Completeness Reduction (`thm:2Vcov_hardness`, `fig:RN3DM`):**
   - Implemented the full polynomial reduction in pure integer arithmetic and verified it on Figure `fig:RN3DM`'s instance $A = \{5, 6, 7, 11, 11\}$ ($n = 5, \sigma = 14, d = 3, n' = 8$): transforms to $F = \{2, 3, 4, 8, 8, 11, 13, 15\}$, forces compulsory odd padding matches $(15,1,16), (13,2,15), (11,3,14)$ ("gold lines"), enforces tight-sum equality $\sum(A-d) + \sum([d+1,n']) = \sum([\sigma-n,\sigma-1]) = 4 + 3 + 2 + 8 + 8 + (4+5+6+7+8) = 55 = 9+10+11+12+13$, and extracts an exact valid length-$16$ schedule and inverse `RN3DM` matching.
   - Flagged minor TeX notation slips on lines `322` (`[n'+1, 2n]` missing prime `'`) and `375-376` (`f_i = f_i = ...` inside piecewise braces).
2. **Exact Greedy Two-Frequency Solver (`thm:two_distinct`) & Base-$(n+1)$ EWPM Encoding (`thm:2VCov_to_EWPM`):**
   - Implemented the $O(n)$ greedy domination algorithm for 2 distinct frequencies $(n_1 \times x, n_2 \times y)$ and cross-checked it exhaustively against a brute-force schedule verifier across all combinations of $(x, n_1, y, n_2)$ with $n_1 + n_2 \le 7$, confirming 100% agreement on both feasibility and emitted schedules.
   - Verified base-$(n+1)$ digit uniqueness $W = \sum_{i=1}^p n_i (n+1)^{i-1}$ recovering exact frequency multiplicities $n_i$ from the `EWPM` edge weight sum.
3. **AM–HM Lower Density Threshold `1` & Non-Existence of Upper Threshold (`thm:lower_density_threshold`, `thm:upper_density_threshold`):**
   - Verified the exact distance-sum bound $\sum_{i=1}^n \mathrm{dist}(i) \le (k-1)n^2 \implies \sum f_i \le n^2$ (`eq:distance_bound`) and exact rational AM–HM / Cauchy–Schwarz inequality $\big(\sum f_i\big)\big(\sum 1/f_i\big) \ge n^2 \implies \mathrm{Dens}(F) \ge 1$ for all $k \ge 2$.
   - Verified the tight odd-frequency instance $F_n = \{1, 3, 5, \dots, 2n-1\}$: checked validity of the palindrome schedule `(2n-1, ..., 3, 1, 1, 3, ..., 2n-1)` for $n = 1..25$, confirmed exact sum $\sum(F_n) = n^2$ (so bumping *any* single element makes $\sum > n^2$ and destroys schedulability), and verified $\mathrm{Dens}(F_4) = 176/105 > 1.264$ (exceeding the infinite `Pinwheel Covering` upper threshold `~1.264` while remaining fragile!).
