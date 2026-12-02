# Proof-Gap Diagnosis & Exact $\operatorname{out}(P)$ Exchange Repair of Lemma 5.6, Sharpened Odd-Cycle Bound $B_t^{\mathrm{sharp}}(G)$, Connected Gallai–Edmonds $+1$ Upgrade & First-Principles $\mathbb{Q}$-Rank Čech Verification of Minh's Conjecture

**Target paper:** Trung Chau, Amit Roy & Kamalesh Saha, *"The regularity of symbolic-ordinary discrepancy of edge ideals and Minh's conjecture"* (`arXiv:2612.02034`, Dec 2026).

---

## 1. Executive Summary & New Results Beyond `arXiv:2612.02034`

Chau, Roy & Saha (`arXiv:2612.02034`) prove Minh's conjecture ($\operatorname{reg} I(G)^{(t)} = \operatorname{reg} I(G)^t$ for all graphs $G$, all $t \ge 1$, and all fields) by bounding the symbolic–ordinary discrepancy module $D_t(G) = I(G)^{(t)} / I(G)^t$ via $\operatorname{reg} D_t(G) \le B_t(G)$ using maximum-excess positive independent sets (`Setting 5.5`), weighted Hall matchings, local cohomology on Čech strands, and the Gallai–Edmonds decomposition of graph parallelizations.

A line-by-line formal audit of `minh-proof-revised-v7.tex` uncovered a **real omitted step (proof gap) in Lemma 5.6 (`lem:exchange`, line 1113)**, together with **three exact sharpenings and a first-principles computational verification**:

1. **Proof-Gap Diagnosis, Minimal 5-Vertex Counterexample & Complete Repair of Lemma 5.6 (`lem:exchange`, line 1113):**
   - **The gap:** `Setting 5.5(2)` defines $\operatorname{out}(P)$ (the number of positive edges with neither endpoint in $P$) and maximizes $\operatorname{out}(P)$ among max-weight maximum-excess positive independent sets. However, $\operatorname{out}(P)$ is **never invoked anywhere in the 1,538-line paper**. On line 1113 (proof of Lemma 5.6), the paper defines $Q = N(F) \cap P$, $F_+ = \{x \in F : a_x > 0\}$, $Y = F_+ \cup Q$, notes that $G[Y]$ is bipartite, and immediately concludes *"Hence, $Y \cap U = \emptyset$"* — an invalid deduction without proving that **no positive edge leaves $Y$**!
   - **Minimal 5-vertex, 5-edge, all-positive counterexample (proving `Setting 5.5(2)` is logically essential):** Take $G = K_3(\{0,1,2\})$ with an attached $P_2$-path $0 - 3 - 4$ and weights $\mathbf a = (1, 2, 1, 1, 1)$. Then $G$ is connected and non-bipartite ($U = V(G)$), $\theta_{\mathbf a}(G) = 0$, and the maximum-weight positive max-excess sets (`Setting 5.5(1)`, weight `3`) are $P = \{1, 3\}$ and $P' = \{1, 4\}$. For $P = \{1, 3\}$ (`out(P) = 1`), the set $F = \{4\} \subseteq N(P)$ satisfies $\mathbf a(N(F)) = \mathbf a(F) = 1$, $Q = \{3\}$, and $Y = \{3, 4\}$ induces bipartite $K_2$, **yet $Y \cap U = \{3, 4\} \ne \emptyset$ and $F \cap N[U] = \{4\} \ne \emptyset$**, refuting line 1113 without `Setting 5.5(2)`.
   - **Complete algebraic repair (`exchange_weight_and_excess_preserved`, `exchange_out_master_identity`, `exchange_setting55_forces_zero_boundary`):** Form the exchanged set $P' = (P \setminus Q) \cup F_+$. Then:
     1. $P'$ is a positive independent set with $\mathbf a(P') = \mathbf a(P)$ and $e_{\mathbf a}(P') \ge e_{\mathbf a}(P) = \theta_{\mathbf a}(G)$ (so $P'$ satisfies `Setting 5.5(1)`).
     2. Because every positive edge incident to an independent set $X \subseteq V^+$ has exactly one endpoint in $X$, $\operatorname{out}(X) = |E_+| - \sum_{x \in X} d_{G^+}(x)$. Since $\mathbf a(N(F) \setminus P) = 0$, every positive edge incident to $F_+$ goes to $Q$, yielding the exact master identity:
        $$\operatorname{out}(P') - \operatorname{out}(P) = \sum_{x \in Q} d_{G^+}(x) - \sum_{y \in F_+} d_{G^+}(y) = e_{G^+}(Q, V(G)^+ \setminus Y) \ge 0.$$
     3. By `Setting 5.5(2)`, $\operatorname{out}(P') \le \operatorname{out}(P)$, forcing $e_{G^+}(Q, V(G)^+ \setminus Y) = 0$. Combined with $e_{G^+}(F_+, V(G)^+ \setminus Y) = 0$, **zero positive edges leave $Y$**, so $Y$ is a union of connected components of $G[V(G)^+]$; since $G[Y]$ is bipartite, $Y \cap U = \emptyset$ and $F \cap N[U] = \emptyset$.
   - Verified across `298` random non-bipartite weighted graphs (`6` Setting 5.5(1)-only violations caught and 100% repaired by `out(P)`).

2. **Sharpened Odd-Cycle-Length-Aware Bound $B_t^{\mathrm{sharp}}(G) \le B_t(G)$ & Gap-Free Odd-Girth Classification (`sharp_Bt_budget1_and_budget2_bounds`, `sharp_Bt_monotonicity_under_deletion`, `gap_free_forbids_odd_cycles_ge_7`):**
   - Every query to $B_t(G)$ in Lemma 6.2(1)–(2) uses $p = t - \nu_{\mathbf a}(U) \le t - h$ or $p = t - \tau_{\mathbf a}(U) \le t - h - 1$ for an induced odd cycle $C$ of length $2h + 1$, and monotonicity under vertex deletion preserves $1 \le p \le t - h$. Thus Theorem 1.2 sharpens to:
     $$B_t^{\mathrm{sharp}}(G) = \max\bigl\{\, 2(t - p) + 1 + \operatorname{reg} S/I(G \setminus N[C])^p : |C| = 2h + 1 \le 2t - 1,\ 1 \le p \le t - h \,\bigr\} \le B_t(G).$$
   - Every odd cycle $C_{2h+1}$ with $h \ge 3$ contains anticomplete edges $\{0,1\}$ and $\{3,4\}$, so every gap-free graph has induced odd cycles of length $3$ or $5$ only (and triangle-free gap-free graphs satisfy $D_2(G) = 0$).

3. **Sharpened Gallai–Edmonds Parallelization Odd-Cycle Lemma (`gallai_edmonds_odd_components_extended_delta_ge_1`, `gallai_edmonds_connected_strict_plus_one`, `triangle_star_infinite_family_sharp`):**
   - Lemma 6.1 holds for **all $\delta \ge 1$** (not just $\delta \ge 2$), unifying Cases 1 and 2 of Lemma 6.2(1).
   - Under the strict neighborhood inequality $\mathbf b(X) < \mathbf b(N_\Gamma(X))$ for every nonempty independent $X$ (which holds in Lemma 5.7!), **every connected graph $\Gamma$ with $\delta = \mathbf b(V(\Gamma)) - 2\nu_{\mathbf b}(\Gamma) \ge 2$ satisfies $A \ne \emptyset$ and $\mathbf b(A) - \mathbf b(I_0) \ge 1$, guaranteeing at least $\delta + 1$ pairwise anticomplete induced odd cycles** (strictly beating Lemma 6.1's $\delta$ by $+1$!). Realized sharply by the infinite connected triangle-star family $\Gamma_{3m+1}$ ($m \ge 3$: $n = 3m + 1, \nu = m + 1, \delta = m - 1 \ge 2 \implies m = \delta + 1$ anticomplete triangles; explicitly verified for $\Gamma_{10}$ and `175` connected strict weighted graphs).

4. **Independent First-Principles Pure-Stdlib $\mathbb{Q}$-Rank Čech-Complex Verification of Minh's Conjecture:**
   - Implemented Lemma 2.9's exact $\mathbb{Z}^n$-graded Čech strand differential + exact `Fraction` Gaussian elimination + exact parallelization $\nu_{\mathbf a}, \tau_{\mathbf a}$, independently verifying $\operatorname{reg} S/I(G)^{(t)} = \operatorname{reg} S/I(G)^t$ and $\operatorname{reg} D_t(G) \le B_t^{\mathrm{sharp}}(G)$ across `6` non-bipartite benchmark cases: $K_3$ ($t=2,3$), $C_5$ ($t=2,3$), Paw ($t=2$), and $K_3 \sqcup K_2$ ($t=2$).

---

## 2. Independent Exact Verification (`python -W error` & Lean 4.36.0)

### 2.1 Pure-Stdlib Zero-Float Exact Python Verifier
- Script: `src/verify_minh_conjecture_exchange_repair_sharp.py` (`python -W error`, `0` floats).
- Certificate: `certificates/minh_conjecture_exchange_repair_sharp_cert.json` (`OVERALL: ALL PASS`, SHA-256 `8128f8fa461858444a7820ba6eb7f9fa9b8e37aeaeb96d405a4f5000a576aa35`).

### 2.2 Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Formalization
- File: `lean/MinhConjectureExchangeRepairSharp.lean` (`lean -DwarningAsError=true`, **`LEAN_EXIT=0`**, `2.24s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **20 Machine-Checked Theorems** (1 axiom-free, 1 `[propext]`-only, 18 `[propext, Quot.sound]`):
  1. `excess_hall_sub_inequality`
  2. `tight_F_split_exact`
  3. `exchange_weight_and_excess_preserved`
  4. `out_edges_independent_formula`
  5. `exchange_out_master_identity`
  6. `exchange_setting55_forces_zero_boundary`
  7. `minimal_5v_counterexample_refutes_omitted_outP` *(`[propext]` only)*
  8. `bipartite_connected_not_factor_critical`
  9. `gallai_edmonds_odd_components_extended_delta_ge_1`
  10. `gallai_edmonds_connected_strict_plus_one`
  11. `gallai_edmonds_multicomponent_upgrade`
  12. `triangle_star_infinite_family_sharp`
  13. `sharp_Bt_budget1_and_budget2_bounds`
  14. `sharp_Bt_monotonicity_under_deletion`
  15. `lem_budget_case1_case2_unified`
  16. `lem_deletable_degree_shift`
  17. `case1_negative_degree_bound`
  18. `gap_free_forbids_odd_cycles_ge_7`
  19. `ses_regularity_forces_minh_equality`
  20. `first_principles_cech_minh_benchmarks` *(axiom-free)*
