# Sweep #4712 — Order-Optimal Matrix Completion via Nuclear Norm Minimization (`arXiv:2612.05894`, Cycle #338)

- **Date:** 2026-12-04
- **Paper:** *Achieving Order-Optimal Matrix Completion via Nuclear Norm Minimization*, `arXiv:2612.05894` (`cs.LG` / `math.ST`)
- **Contribution:** [#4610 — `contributions/2026-12-04_order_optimal_matrix_completion/NOTE.md`](../contributions/2026-12-04_order_optimal_matrix_completion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4737` | **Lemma ID:** `LEM-2026-12-04-333315698`
- **Verification:** **CLEAN PASS** — pure-stdlib `Fraction` & finite-field verifier `OVERALL: ALL PASS` (SHA-256 `bd6b4d508d08c4da8bf61cbb14673f3d968806ce44367d7992f7cd5b595ef236`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Exact $7! = 5040$ Permutation-Batch U-Statistic Equivalence (`Prop. batchrep`, `eq:ustat`–`eq:tel`):** Verified entrywise match over all $5040$ permutations on the noncommuting §2.3 benchmark ($n=2, m=7$, $b_k = \lfloor 7/k \rfloor$) for $k=1,2,3$ and exact telescoping $\mathcal{P}_T Y_k = W_{k-1} - W_k$.
2. **Inverse-Degree Moment-Batch Cancellation & Block $L_s(S)$ Sharpness (`Prop. approxcert`, `T1`–`T11`):** Formalized $\|v_{ij}\|_F^2 = P_{ii} + Q_{jj} - P_{ii}Q_{jj} \le 2a$, floor half bound $m \le 2kb$, and inverse-degree cancellation $k s_k = 4K$.
3. **Field-Free Support Coherence & Disagreement Witness Counting (`Lem. ff-bases`, `Lem. ff-zero`, `Prop. ff-witness`, `T12`–`T20`):** Verified finite-field rank-loss under deletions over $\mathbb{F}_2,\mathbb{F}_3,\mathbb{F}_5$, Rónyai's upper-triangular evaluation matrix over $\mathbb{F}_3$, and constructive witness cost bounds $L^2(r-b) \le 2d, L t \le d$.
