# Cycle #465 — arXiv:2611.38348 (`Non-realizability of 4091 topological prismatoids`)

**Authors:** Yiwen Chen, Amy Wiebe (University of British Columbia, Okanagan)
**Source:** [arXiv:2611.38348](https://arxiv.org/abs/2611.38348) (`2611.38348.tex`)

## Key Findings & Independent Verification

1. **Exact Criado–Santos 4,091 Collection Census & Sparsity Breakdown (`tab:counts`):**
   - Verified the vertex distribution from $n = 14$ to $28$ (`4, 36, 209, 372, 481, 665, 695, 634, 435, 274, 176, 76, 26, 7, 1`), summing identically to `4,091` (noting footnote correction relative to `4,093` prose mention).
   - Verified certificate summand sparsity: `1,946` (`47.57%`) use $3$ summands and `1,276` (`31.19%`) use $4$ summands (`3,222` combined, leaving `869` in `[5, 18]`), every summand formed from products of at most $2$ positive generators of degree $\le 3$.
2. **Santos Strong $d$-Step Dimension Bridge ($D = n - d$):**
   - Verified across all $n \in [14, 28]$ at $d = 5$ that $N = 2(n-d) = 2D$ and minimum lifted width $\ell + n - 2d \ge 6 + n - 10 = n - 4 = D + 1 > D = N - D$, specifically recovering the $n=14 \implies \dim 9$, $n=25 \implies \dim 20$ (Matschke–Santos–Weibel 2015), and $n=48 \implies \dim 43$ (Santos 2012) dimensions.
3. **Symbolic $6\times 6$ Reduced Slack Matrix & Grassmann–Plücker Certificate Check:**
   - Implemented an exact polynomial determinant evaluator over $\mathbb{Q}[x_1, x_2, x_3]$ for $6\times 6$ minors $p_{i,F}(x) = \varepsilon_F \det(u_{b_1}, \dots, u_{b_5}, u_i)$ and verified a canonical 3-summand degree-$\le 3$ (product degree $\le 6$) non-realizability certificate $\frac{1}{3}g_1(x) + \frac{1}{3}g_2(x) + \frac{1}{3}g_3(x) \equiv 0$.
