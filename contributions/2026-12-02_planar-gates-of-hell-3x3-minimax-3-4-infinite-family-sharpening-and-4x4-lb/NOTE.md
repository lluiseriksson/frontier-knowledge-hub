# Planar Gates of Hell: Exact $3 \times 3$ Minimax Star Discrepancy ($= 3/4$), Infinite-Family Sharpening of Theorems 1 & 2, & $4 \times 4$ Lower Bound ($5/6$)

- **Original Paper:** Balázs Maga (HUN-REN Alfréd Rényi Institute of Mathematics), *"The planar Gates of Hell problem via recursive matrix sparsification"*, [arXiv:2612.02393](https://arxiv.org/abs/2612.02393) (2026).
- **Author Attribution Policy:** The resolution of the planar Gates of Hell problem ($D_n(\mu) \le (\frac{1}{2}\lceil \log_2 n \rceil + 1)/n$, Theorem 1), the $O(n^2)$ recursive matrix sparsification theorem ($d_*(A, P) \le \frac{1}{2}\lceil \log_2 n \rceil$, Theorem 2), monotone transport (Lemma 3), single-split rounding (Lemma 4), and quantile transport reduction belong to Balázs Maga (arXiv:2612.02393). Our contribution establishes the exact $3 \times 3$ minimax constant, sharpens Theorems 1 and 2 across an infinite family covering $58.5\%$ of all logarithmic scales, certifies a $4 \times 4$ lower bound ($5/6$), and sharpens the rectangular metric bound $d_\square$.

## Summary of New Results

1. **Exact $3 \times 3$ Minimax Star Discrepancy Theorem ($\max_{A \in \mathcal{B}_3} \min_{P \in S_3} d_*(A, P) = 3/4 < 1$):**
   - Gives an explicit 6-case $O(1)$-comparison rounding algorithm proving universally in Lean 4 (`birkhoff3_upper_3_4`, `0 Classical.choice`) that every $3 \times 3$ doubly stochastic matrix $A$ admits a permutation matrix $P \in S_3$ with $d_*(A, P) \le 3/4$ (strictly below Maga's $1 = \frac{1}{2}\lceil \log_2 3 \rceil$), also checked across $4{,}186$ exact rational $\mathcal{B}_3$ grid matrices.
   - Certifies in ZERO-AXIOM Lean 4 (`birkhoff3_witness_3_4_tight`) that $A_3^* = \frac{1}{4}\begin{pmatrix} 1 & 2 & 1 \\ 2 & 0 & 2 \\ 1 & 2 & 1 \end{pmatrix} \in \mathcal{B}_3$ attains $\min_{P \in S_3} d_*(A_3^*, P) = 3/4$.

2. **Infinite-Family Sharpening of Theorems 1 & 2 ($58.5\%$ of All Logarithmic Scales: $2^{h-1} < n \le 3 \cdot 2^{h-2}$):**
   - Proves universally in Lean 4 (`balanced_split_leaves_size_le_3`) that $h - 2$ balanced binary splits of any $n \le 3 \cdot 2^{h-2}$ leave every block of size $\le 3$.
   - Replacing the final binary split on size-$3$ blocks with our exact $O(1)$ $3 \times 3$ base case preserves $O(n^2)$ runtime while strictly sharpening:
     $$d_*(A, P) \le \frac{1}{2}\lceil \log_2 n \rceil - \frac{1}{4}, \qquad D_n(\mu) \le \frac{\frac{1}{2}\lceil \log_2 n \rceil + \frac{3}{4}}{n}$$
     for all $n$ with $2^{h-1} < n \le 3 \cdot 2^{h-2}$ ($n = 3, 5, 6, 9..12, 17..24, 33..48, \dots$).

3. **Exact $4 \times 4$ Minimax Lower Bound ($5/6$) & Rectangular Discrepancy Sharpening ($d_\square \le 2\lceil \log_2 n \rceil - 1$):**
   - Certifies in ZERO-AXIOM Lean 4 (`birkhoff4_witness_5_6_lb`) that $A_4^* = \frac{1}{6}\begin{pmatrix} 1 & 2 & 2 & 1 \\ 2 & 0 & 0 & 4 \\ 2 & 0 & 3 & 1 \\ 1 & 4 & 1 & 0 \end{pmatrix} \in \mathcal{B}_4$ satisfies $\min_{P \in S_4} d_*(A_4^*, P) = 5/6$ across all $24$ permutations.
   - Direct stage-by-stage counting (Stage 0 has only 1 root block) sharpens the rectangular discrepancy bound from $4 d_* \le 2\lceil \log_2 n \rceil$ to $d_\square(A, P) \le 2\lceil \log_2 n \rceil - 1$.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_planar_gates_of_hell_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: c6631d343fdafa18`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `PlanarGatesOfHellSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `2` ZERO-AXIOM theorems).
