# Sweep #307 — Fractionally 4-Critical Planar Triangulations: Exact Hall Ratio rho(G_1)=15/4, Pair-Mass Conservation Law & Exponential-to-Linear Theta(1/t) Criticality Gap Gluing (`arXiv:2612.00735`)

- **Date (UTC):** 2026-12-02T11:51:00Z
- **Original author(s):** Zhou Guofei ([arXiv:2612.00735](https://arxiv.org/abs/2612.00735))
- **Contribution:** `contributions/2026-12-02_fractionally-4-critical-planar-triangulations-exact-hall-ratio-and-linear-gap-gluing` (#287)
- **Verification:** Python `0/0/0` (`deab07507f368175`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Complete Zero-Float Audit (`0/27` errors) & Axiom-Free Unimodular Rank-17 Certificate:** independently verified all 51 edges, 34 faces, $K_4$-freeness, seam degrees $(7,7,8,8)$, all 1,060 independent sets of $A-e_P-e_Q$, all 6 clique covers, 6 four-colorings, exact integer inverse $M_{17}M_{17}^{-1}=I_{17}$ (axiom-free in Lean 4), and all 27 Table 1 rows.
  - **Exact Hall Ratio $\rho(G_1) = 15/4$:** exhaustive SOS DP over all $2^{19}-1 = 524,287$ nonempty subgraphs determines $\rho(G_1) = 15/4 = 3.75$ (strictly above $19/6$, attained on $H_{15} = V(A)\setminus\{8,10,11,16\}, \alpha=4$; exact profile `3,7,11,15,18,19`).
  - **Pair-Mass Conservation Law & Exponential-to-Linear $\Theta(1/t)$ Gluing Sharpening:** proves $p^-(F_P)-p^+(F_P) \ge 6(4-c)$ (showing Zhou Guofei's multiplicative gluing decays exponentially as $O(7^{-t})$), constructs an explicit 11-set balanced cost-4 witness $X_0$ ($p^-=p^+=1/2$) + 19-set optimal strict witness $X_1$ ($c=47/12, 7/12 \to 1/12$) (both certified axiom-free in Lean 4) + all 27 exact rational primal colorings, establishing the two-sided exact law $\frac{1}{130t} \le 4 - \chi_f(G_t - f) \le \frac{4}{3t+1}$ for all $t \ge 1, f \in E(G_t)$.
