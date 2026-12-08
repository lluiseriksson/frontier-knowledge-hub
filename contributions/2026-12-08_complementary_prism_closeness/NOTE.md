# Cycle #1450 — Closeness, Residual Closeness, and Additional Closeness of Complementary Prism Graphs

- **Source:** [arXiv:2612.06989](https://arxiv.org/abs/2612.06989) (`math.CO`, `23_ComplPrizm.tex`)
- **Author:** Chavdar Dangalchev (Institute of Mathematics and Informatics, Bulgarian Academy of Sciences)
- **Domain:** Graph Theory / Network Centrality & Robustness

## Core Exact Theorems Verified
1. **Cartesian Prism Law (Theorem 1):** Using exponential-distance closeness $C(G) = \sum_{i \neq j} 2^{-d(i,j)}$, the Cartesian product $G \square K_2$ obeys
   $$C(G \square K_2) = 3 C(G) + n.$$
2. **Universal Complementary Prism Formula (Theorem 2):** Regardless of edge count $|E|$, clearing denominator $8$ yields
   $$8 C(G \overline{G}) = \sum_{u \in V} |N_2(u)| + \sum_{\overline{u} \in \overline{V}} |N_2(\overline{u})| + 9n^2 - n.$$
   All edge terms $+6|E|$ and $-6|E|$ cancel between $G$ and $\overline{G}$.
3. **Complete Graph $K_n \overline{K_n}$ (Theorems 3–5):** $N_2(K_n) = N_2(\overline{K_n}) = 0$, giving $8C = 9n^2 - n$, $8R = 9n^2 - 7n - 2$ (isolating vertex $n+1$ drops by $(6n+2)/8$), and $8A = 9n^2 - n + 6$ (adding $(\overline{1}, \overline{2})$ adds $6/8 = 3/4$).
4. **Star Graph $S_n \overline{S_n}$ ($n \ge 3$, Theorems 6–8):** $N_2(S_n) = (n-1)(n-2)$, $N_2(\overline{S_n}) = 0$, giving $4C = 5n^2 - 2n + 1$, $4R = 5n^2 - 5n$, and $4A = 5n^2 - n + 2$.
5. **Path $P_n \overline{P_n}$ ($n \ge 5$) and Cycle $C_n \overline{C_n}$ ($n \ge 8$, Theorems 9–14):** Exact piecewise closed forms verified in $\mathbb{Q}$ (`Fraction`) and cleared-denominator $\mathbb{N}$: $8C(P_n \overline{P_n}) = 9n^2 + 3n - 6$, $8R(P_n \overline{P_n}) = 9n^2 - 7$, $8A(P_n \overline{P_n}) = 9n^2 + 3n + 8$; $8C(C_n \overline{C_n}) = 9n^2 + 3n$, $8R(C_n \overline{C_n}) = 9n^2 + 2$, $8A(C_n \overline{C_n}) = 9n^2 + 3n + 14$. Note: exact BFS verification spots a minor arithmetic typo in Eq. (20) at $n=4$ (`C(C_4 \overline{C_4}) - 15/8 = 18 - 15/8 = 129/8 = 16.125`, whereas the paper printed `16.625`, the $P_4 \overline{P_4}$ value).
