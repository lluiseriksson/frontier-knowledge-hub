# Exact Hall Ratio $\rho(G_1) = 15/4$, Pair-Mass Conservation Law, and Exponential-to-Linear $\Theta(1/t)$ Criticality Gap Sharpening for Zhou Guofei's Fractionally 4-Critical Planar Triangulations (`arXiv:2612.00735`)

- **Original Paper & Author Attribution:** Zhou Guofei (School of Mathematics, Nanjing University; `gfzhou@nju.edu.cn`), *"An infinite family of fractionally 4-critical planar triangulations"*, [`arXiv:2612.00735`](https://arxiv.org/abs/2612.00735) (December 2026).
- **Attribution Boundary:** Zhou Guofei constructed the 19-vertex 4-connected $K_4$-free planar triangulation block $A$, proved Lemma 1 (the weighted independent-set bound $w(I) \le 6 + \delta_P(I) + \delta_Q(I)$, the six four-colorings of $A + h_P + h_Q$, the $17 \times 17$ unimodular obstruction minor, and the 27 orbit deletion witnesses in Table 1), and proved Theorem 1 showing that the chain triangulation $G_t$ on $15t + 4$ vertices satisfies $\alpha(G_t) = 6t$ and $\rho(G_t) < 4 = \chi_f(G_t)$ with $\chi_f(G_t - f) < 4$ for every edge $f \in E(G_t)$, refuting Conjectures 3.5 and 3.7 of Gimbel, Kündgen, Li, and Thomassen.
- **Our New Extensions & Independent Machine Verification (Lluis Eriksson, `editor@airr.science`):**
  1. **Complete Zero-Float Independent Audit (`0/27` errors):** Independently verified all 51 edges, 34 faces, $K_4$-freeness, seam degrees $(7,7,8,8)$, reflection involution $\sigma$, exhaustive Lemma 1(1) over all $1,060$ independent sets of $A - e_P - e_Q$ (`max excess = 0`, `102` tight sets), all 6 clique-cover rows, all 6 four-colorings, the exact integer inverse $M_{17} M_{17}^{-1} = I_{17}$ (unimodular, $\det = +1$, certified axiom-free in Lean 4), and all 27 Table 1 deletion rows covering all 51 edges under $\sigma$.
  2. **Exact Hall Ratio $\rho(G_1) = 15/4$:** By exhaustive subset-over-supersets DP over all $2^{19} - 1 = 524,287$ nonempty subgraphs of $G_1 = A$, we determine the exact Hall ratio
     $$\rho(G_1) = \frac{15}{4} = 3.75 < 4,$$
     strictly larger than $|V(G_1)|/\alpha(G_1) = 19/6$, attained on $H_{15} = V(A) \setminus \{8, 10, 11, 16\}$ with $\alpha(H_{15}) = 4$ (with exact maximum subgraph orders $(3, 7, 11, 15, 18, 19)$ for $\alpha = 1, \dots, 6$).
  3. **Universal Dual Lower Bound on $\chi_f(G_t - f)$:** Computing the exact single-block deletion excess $E(f) = \max_{I \in \mathcal{I}((A-f)-e_P-e_Q)} [w(I) - 6 - \delta_P(I) - \delta_Q(I)]$ across all 27 orbits yields $E(f) \le 2$ (and $E(f) = 1$ on all four port-boundary edges, so seam deletions have total excess $\le 1 + 1 = 2$). Summing over $t$ blocks proves $w(I) \le 6t + 2$ for every independent set of $G_t - f$, giving
     $$\chi_f(G_t - f) \ge \frac{24t}{6t + 2} = 4 - \frac{4}{3t + 1} \qquad \forall\, t \ge 1,\ \forall\, f \in E(G_t),$$
     and in particular $\lim_{t \to \infty} \chi_f(G_t - f) = 4$.
  4. **Exact Pair-Mass Conservation Law & Exponential-to-Linear ($\Theta(7^{-t}) \to \Theta(1/t)$) Criticality Gap Sharpening:**
     - From Lemma 1(1), every normalized fractional coloring of the flipped block $F_P = A - e_P + h_P$ of cost $c$ obeys the exact attenuation law
       $$p^-(F_P) - p^+(F_P) \ge 6(4 - c), \qquad p^-(F_P) \ge 7(4 - c).$$
     - Consequently, Zhou Guofei's multiplicative-scaling gluing ($s_{i+1} = s_i p_i^+/p_{i+1}^-$, mixing only with the zero-pair-mass four-coloring) suffers an exponential decay $O(7^{-t})$ in the constructed gap $4 - C$.
     - We discover an explicit **11-set exact cost-4 balanced fractional coloring $X_0$ of $F_P$** with $p^-(X_0) = p^+(X_0) = 1/2$, together with the **19-set optimal strict coloring $X_1$** ($c_1 = 47/12$, $p^-_1 = 7/12$, $p^+_1 = 1/12$) — both certified axiom-free in Lean 4 — and exact rational primal strict colorings for all 27 focal orbits (min gap $1/12$, $p_L, p_R \in [1/12, 9/10]$).
     - The three-way convex mixture $X(g, p_{\mathrm{out}}) = 12g X_1 + (2p_{\mathrm{out}} - 2g) X_0 + (1 - 2p_{\mathrm{out}} - 10g) X_{\mathrm{col}}$ achieves exact constant cost $4 - g$ and pure additive step $p_{\mathrm{in}} = p_{\mathrm{out}} + 6g$ for all $p_{\mathrm{out}} \in [g, \frac{1}{2} - 5g]$, yielding the **exact two-sided $\Theta(1/t)$ criticality gap law** for every $t \ge 1$ and every $f \in E(G_t)$:
       $$\frac{1}{130\, t} \le 4 - \chi_f(G_t - f) \le \frac{4}{3t + 1}.$$

## Verification & Artifacts
- Pure-$\mathbb{Q}$ Python verifier: `verify_fractionally_4_critical_planar_triangulations.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Lean 4.36.0 formalization: `Fractionally4CriticalPlanarTriangulationsSharp.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM `decide` theorems).
- License: Code/Lean MIT; Notes CC-BY-4.0.
