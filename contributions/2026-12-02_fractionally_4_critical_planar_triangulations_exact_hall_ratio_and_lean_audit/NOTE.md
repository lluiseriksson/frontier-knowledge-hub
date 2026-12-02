# Exact All-$t$ Hall Ratio $\rho(G_t) = \frac{11}{3}$ ($\forall t \ge 2$), Sharp Affine Law $2|V(H)| \le 7\alpha(H) + 2$, & Exact Period-2 Asymptotic Limit $\frac{7}{2}$ for Zhou Guofei's Fractionally 4-Critical Planar Triangulations (`arXiv:2612.00735`)

- **Target Paper:** Zhou Guofei (Nanjing University), *"An infinite family of fractionally 4-critical planar triangulations"* (`arXiv:2612.00735`, `math.CO`, Dec 2026).
- **Relation to Sweep `#307` (`Contrib #287`):** Sweep `#307` independently audited Zhou's 19-vertex block $A$, determined the $t = 1$ Hall ratio $\rho(G_1) = 15/4$, and proved the two-sided $\Theta(1/t)$ criticality gap for $\chi_f(G_t - f)$, leaving open the exact Hall ratio $\rho(G_t)$ for $t \ge 2$ and whether $\rho(G_t)$ stays uniformly bounded away from $4$ as $t \to \infty$. **This contribution completely resolves the all-$t$ Hall ratio and large-subgraph asymptotic limit for EVERY $t \ge 2$.**
- **Contribution ID / Sweep / Opportunity:** Contrib `#291` / Sweep `#311` / `OPP-2026-12-02-337` (Cycle `#109`).
- **Verification Artifacts:**
  - Exact zero-float Python verifier: `src/verify_fractionally_4_critical_triangulations_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `5a3289238d6c475a0e97114b0743438fb2f2ece7ab5d542b601061632c82937e`, certificate `certificates/fractionally_4_critical_triangulations_sharp_cert.json`).
  - Zero-dependency Lean 4.36.0 proof: `lean/Fractionally4CriticalTriangulationsSharp.lean` (`lean -DwarningAsError=true`, `LEAN_EXIT=0`, `7.35s`, `20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` completely axiom-free + `12` `propext`-only in-kernel certificates).

---

## Executive Summary of New All-$t$ Theorems (Extending Zhou 2026 & Sweep `#307`)

Zhou Guofei (`arXiv:2612.00735`) proved only the qualitative inequality $\rho(G_t) < 4$ for his infinite chain of fractionally 4-critical planar triangulations $G_t$ ($|V(G_t)| = 15t + 4$, $\alpha(G_t) = 6t$), and Sweep `#307` determined $\rho(G_1) = 15/4$ for the single-block base case $t = 1$. Using an exact **162-state max-plus seam-DP automaton** over the 7 independent-set profiles of the chordless $C_4$ gluing seams $Q_i \sim P_{i+1}$ and exact integer Bellman–Ford potential certificates, we completely determine the exact Hall ratio and large-subgraph asymptotic limit for **every $t \ge 1$**:

### 1. Theorem B — Exact Hall Ratio for EVERY $t \ge 1$ & Constant Uniform Gap $\frac{1}{3}$
$$\rho(G_t) = \begin{cases} \dfrac{15}{4} = 3.75 & (t = 1), \\[8pt] \dfrac{11}{3} = 3.6666\dots & (\forall\, t \ge 2). \end{cases}$$
- **Why $\rho(G_t)$ strictly drops at $t = 2$ and stays constant for all $t \ge 2$:** All `9` maximizers attaining $15/4$ on $G_1 = A$ require *both* end diagonals $e_P = (6,13)$ and $e_Q = (15,18)$ simultaneously. For every $t \ge 2$, every copy $A_i$ opens at least one port diagonal!
- **Universal Lower Bound (`witness_H11_avoiding_Q_attains_11_3_all_t_cert`):** The explicit 11-vertex induced subgraph $H_{11} = \{0,1,3,4,5,6,7,9,10,12,13\} \subseteq A_1 \setminus Q_1$ completely avoids port $Q_1$ (hence embeds as an induced subgraph of $G_t$ for ALL $t \ge 1$) and has exact $\alpha(H_{11}) = 3$, giving $\rho(G_t) \ge \frac{11}{3}$ for all $t \ge 1$.
- **Universal Upper Bound (`seam_dp_potential_induction_universal` + `pot_11_3`):** On the exact 162-state seam automaton (`69,370` compressed middle-block transitions), the exact integer Bellman–Ford potential $\Phi_{11/3} : \{0,\dots,161\} \to [-22, 0]$ satisfies all three inductive inequalities (base $A_1$, middle $A_i$, terminal $A_t$) with terminal bound $B = 0$, proving:
  $$3 |V(H)| \le 11 \alpha(H) \qquad (\forall\, t \ge 2,\ \forall\, H \subseteq G_t).$$
- **Consequence:** Zhou's infinite family exhibits a **constant uniform Hall-ratio gap $\chi_f(G_t) - \rho(G_t) = \frac{1}{3}$ for ALL $t \ge 2$**, ruling out even an asymptotic version $\limsup_{t\to\infty}\rho(G_t) = 4$ of Gimbel–Kündgen–Li–Thomassen Conjecture 3.5!

### 2. Theorem C — Exact Sharp Affine Large-Subgraph Hall Law & Period-2 Asymptotic Limit $\frac{7}{2}$
- **Universal Affine Upper Bound (`pot_7_2`, $B = 2$ + `max_2V_minus_7alpha_G1 = 2`):** For **EVERY $t \ge 1$ and EVERY induced subgraph $H \subseteq G_t$**:
  $$2 |V(H)| \le 7 \alpha(H) + 2 \quad \Longleftrightarrow \quad |V(H)| \le \frac{7}{2}\alpha(H) + 1.$$
  In particular (`affine_7_2_law_implies_large_subgraph_limit`), every subgraph with $\alpha(H) \ge 7$ already satisfies $|V(H)|/\alpha(H) < \frac{11}{3}$, and as $|V(H)| \to \infty$ the ratio is bounded above by $\frac{7}{2} + \frac{1}{\alpha(H)} \to \frac{7}{2}$.
- **Exact Sharpness of the Slope $\frac{7}{2}$ (`periodic_cycle_7_2_exact_attainment_cert`):** Exact Karp maximum cycle mean analysis over the 162-state automaton certifies that the exact maximum cycle mean is $\frac{7}{2}$ (`has_pos_cycle(7, 2) = False`, `has_pos_cycle(24, 7) = True`, `has_pos_cycle(31, 9) = True`) and extracts an explicit **period-2** middle-block cycle adding $(\Delta |V|, \Delta \alpha) = (14, 4)$ per two blocks ($\frac{14}{4} = \frac{7}{2}$), completing the exact 4-tier rational hierarchy of Zhou's family:
  $$\frac{5}{2} = \lim_{t\to\infty}\frac{|V(G_t)|}{\alpha(G_t)} \;<\; \frac{7}{2} = \lim_{k\to\infty}\sup_{\substack{H\subseteq G_t\\ |H|\ge k}}\frac{|V(H)|}{\alpha(H)} \;<\; \frac{11}{3} = \rho(G_t)_{t\ge 2} \;<\; \frac{15}{4} = \rho(G_1) \;<\; 4 = \chi_f(G_t).$$

### 3. Complete 20-Theorem Pure-Core Lean 4.36.0 Formalization (`0 Classical.choice`, `7.35s`)
Independent zero-dependency Lean 4.36.0 certification of all 51 edges, 34 triangles, $K_4$-freeness, $\sigma$-symmetry, all 6 clique covers AND all `1,060` independent sets of $A - e_P - e_Q$, all 6 four-colorings, the exact shifted unimodular `17 × 17` inverse $M M^{-1} = M^{-1} M = I_{17}$, all 27 rows of Table 1 (`51/51` edge coverage), exact independence witnesses $H_{15}$ (`15/4`) and $H_{11}$ (`11/3`), universal cross-seam cancellation, universal chain order & telescoping weight bound, universal affine dual obstruction, seam trace-matching, and universal max-plus seam-DP potential induction for ALL $t \ge 2$.
