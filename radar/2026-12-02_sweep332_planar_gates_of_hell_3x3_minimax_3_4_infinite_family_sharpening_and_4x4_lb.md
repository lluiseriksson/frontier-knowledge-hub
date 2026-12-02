# Sweep #332 — Planar Gates of Hell via Matrix Sparsification: Exact 3x3 Minimax (= 3/4), Infinite-Family Sharpening of Thms 1 & 2 (58.5% of Scales), 4x4 LB (5/6) & d_square <= 2h-1 (`arXiv:2612.02393`)

- **Date (UTC):** 2026-12-02T14:41:24Z
- **Original author(s):** Balazs Maga ([arXiv:2612.02393](https://arxiv.org/abs/2612.02393))
- **Contribution:** `contributions/2026-12-02_planar-gates-of-hell-3x3-minimax-3-4-infinite-family-sharpening-and-4x4-lb` (#313)
- **Verification:** Python `0/0/0` (`c6631d343fdafa18`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Exact $3 \times 3$ Minimax Star Discrepancy ($= 3/4 < 1$):** explicit 6-case $O(1)$ rounding algorithm proved universally in Lean 4 (`birkhoff3_upper_3_4`) + exact tightness witness $A_3^* = \frac{1}{4}[[1,2,1],[2,0,2],[1,2,1]]$ certified in ZERO-AXIOM Lean 4 across all 6 permutations (`4,186` $\mathcal{B}_3$ grid matrices audited).
  - **Infinite-Family Sharpening of Theorems 1 & 2 ($2^{h-1} < n \le 3 \cdot 2^{h-2}$, $58.5\%$ of All Logarithmic Scales):** stopping balanced binary splits at $h-2$ leaves every block of size $\le 3$ (Lean 4 `balanced_split_leaves_size_le_3`), sharpening Theorem 2 to $d_*(A,P) \le \frac{1}{2}\lceil\log_2 n\rceil - \frac{1}{4}$ and Theorem 1 to $D_n(\mu) \le (\frac{1}{2}\lceil\log_2 n\rceil + \frac{3}{4})/n$ in $O(n^2)$ time.
  - **Exact $4 \times 4$ Lower Bound ($5/6$) & Rectangular Sharpening:** ZERO-AXIOM Lean 4 witness $A_4^* \in \mathcal{B}_4$ attains $\min_{P\in S_4} d_*(A_4^*, P) = 5/6$ across all 24 permutations; direct stage-by-stage counting sharpens $d_\square(A, P) \le 2\lceil\log_2 n\rceil - 1$.
