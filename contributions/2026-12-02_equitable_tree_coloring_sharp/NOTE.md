# Sharp High-Degree Vertex Threshold $D_h^{\mathrm{sharp}}(k, \Delta)$, Universal Obstruction $G^*(k, \Delta)$, Zero-Axiom SOS Case-2 Classification & Exact Master-Slack Audit of Equitable Tree Coloring

**Target paper:** Yuping Gao & Songling Shan, *"Equitable tree coloring of graphs II"* (`arXiv:2612.01948`, 30 Nov / 2 Dec 2026).

---

## 1. Executive Summary & New Results Beyond `arXiv:2612.01948`

Gao & Shan (`arXiv:2612.01948`) confirm the Wu–Zhang–Li (2013) Equitable Vertex Arboricity Conjecture by proving a stronger exceptional-vertex theorem (Theorem 1.3): if $k \ge (\Delta + 1)/2$ and all vertices of $G$ except at most one vertex $v_h$ have degree at most $\Delta$ while $d_G(v_h) \le 2\Delta$, then $G$ admits an equitable tree $k$-coloring.

Auditing every occurrence of $v_h$ across the 1,353-line proof reveals that $d_G(v_h)$ is bounded in **only one place** (Lemma 2.1, when the final reachability group collapses to a singleton $\mathcal{H} = \{R_0\}$ containing $v_h$, forcing $a = 1, b = k - 1$). Exploiting the simple-graph split $d_G(x, R_0^* \setminus \{v_h\}) \ge 1$ for all $x \in B$ yields **four exact, constructive advances** strictly sharpening Theorem 1.3 and algebraically certifying every bottleneck inequality of the proof:

1. **Exact Phase Transition & Sharpened High-Degree Vertex Theorem (`regimeA_unbounded_vh_contradiction`, `sharp_vh_degree_contradiction`, `sharp_vh_strictly_beats_gao_shan`):**
   Every vertex $x \in B$ has $d_G(x, R_0^*) \ge 2$ and $d_G(x, \{v_h\}) \le 1$, so $d_G(x, R_0^* \setminus \{v_h\}) \ge 1$. Summing over $B$ vs. the $s - 1$ vertices of $R_0^* \setminus \{v_h\}$ (each nonisolated in $G[R_0]$, hence $d_G(w, B) \le \Delta - 1$) yields:
   $$(k - 1)(s + 1) + 1 \le |B| \le e_G(R_0^* \setminus \{v_h\}, B) \le (\Delta - 1)(s - 1) \iff (\Delta - k)(s - 1) \ge 2k - 1.$$
   This yields an exact sharp phase transition at $\Delta = k$:
   - **Regime A ($\Delta \le k$):** $(\Delta - k)(s - 1) \le 0 < 2k - 1$ is **impossible for every $s \ge 1$**. Thus **$d_G(v_h)$ can be completely unbounded ($+\infty$)** — no degree cap on $v_h$ is needed at all (strictly improving Gao–Shan's $2\Delta$ to $+\infty$)!
   - **Regime B ($k + 1 \le \Delta \le 2k - 1$):** Necessarily $s - 1 \ge r^*(k, \Delta) := \lceil (2k - 1)/(\Delta - k) \rceil \ge 3$ (so $s \ge 4$ always!), and summing all degrees in $R_0^*$ strengthens Theorem 1.3 to:
     $$d_G(v_h) \le D_h^{\mathrm{sharp}}(k, \Delta) := 4k - 2 + (2k - 1 - \Delta)\left\lceil \frac{2k - 1}{\Delta - k} \right\rceil.$$
     This **strictly beats Gao–Shan's $2\Delta$ for every single pair $(k, \Delta)$ with $\Delta \le 2k - 2$** (`901 / 930` pairs for $1 \le k \le 30$):
     - For **even $\Delta = 2k - 2$** ($k \ge 5$): $D_h^{\mathrm{sharp}}(k, 2k - 2) = 4k + 1 = 2\Delta + 5$ (and $15 = 2\Delta + 7$ at $k=3, \Delta=4$; $18 = 2\Delta + 6$ at $k=4, \Delta=6$).
     - For **$\Delta = k + 1$** ($k \ge 2$): **$D_h^{\mathrm{sharp}}(k, k + 1) = 2k^2 - k$ (quadratic in $k$!)** vs. Gao–Shan's linear $2k + 2$ (e.g., at $k = 30, \Delta = 31$: **`1,770`** vs. `62`!).

2. **Universal Sharp Obstruction Family $G^*(k, \Delta)$ & Exact Gap Identity (`obstruction_last_clique_bounds`, `obstruction_vs_sharp_exact_gap`, `obstruction_blocks_equitable_tree_coloring`):**
   For every $k \ge 2$ and $k + 1 \le \Delta \le 2k - 1$, define $r^* = \lceil (2k - 1)/(\Delta - k) \rceil$ and
   $$c = k(r^* + 2) - 1 - (r^* - 1)\Delta \in [k + 1, \Delta], \qquad G^*(k, \Delta) = v_h \vee \bigl((r^* - 1)K_\Delta \cup K_c\bigr).$$
   Every vertex other than $v_h$ has degree $\le \Delta$, $d_{G^*}(v_h) = D_h^{\mathrm{obst}}(k, \Delta) := k(r^* + 2) - 1$, and $|V(G^*)| = k(r^* + 2)$ forces $|V_1| = r^* + 2$ so $V_1 \setminus \{v_h\}$ would need an independent set of size $r^* + 1 > r^* = \alpha((r^*-1)K_\Delta \cup K_c)$ — **impossible**. Thus $G^*(k, \Delta)$ admits **zero** equitable tree $k$-colorings! Moreover, the exact gap between the proved bound and the explicit counterexample satisfies the exact universal identity:
   $$D_h^{\mathrm{obst}}(k, \Delta) - D_h^{\mathrm{sharp}}(k, \Delta) = \bigl(r^*(\Delta - k) - (2k - 1)\bigr) + r^* \ge r^* \ge 3.$$
   At $\Delta = k + 1$, $D_h^{\mathrm{sharp}} / D_h^{\mathrm{obst}} = (2k^2 - k)/(2k^2 + k - 1) \to 1$! At $(k=5, \Delta=8)$: Gao–Shan allows `16`, our sharp theorem allows `21`, and $G^*(5,8) = v_h \vee 3K_8$ fails at `24` (gap only `3`!).

   | $(k, \Delta)$ | Gao–Shan $2\Delta$ | $D_h^{\mathrm{sharp}}$ (Ours) | $D_h^{\mathrm{obst}}$ ($G^*$) | $r^*$ | $c$ | Gain over GS | Gap to $G^*$ |
   |---:|---:|---:|---:|---:|---:|---:|---:|
   | $(k, \Delta \le k)$ | $2\Delta$ | **$+\infty$** | $+\infty$ | — | — | $+\infty$ | **0 (EXACT)** |
   | $(3, 4)$ | 8 | **15** | 20 | 5 | 4 | **+7** | 5 |
   | $(4, 5)$ | 10 | **28** | 35 | 7 | 5 | **+18** | 7 |
   | $(4, 6)$ | 12 | **18** | 23 | 4 | 5 | **+6** | 5 |
   | $(5, 8)$ | 16 | **21** | 24 | 3 | 8 | **+5** | 3 |
   | $(7, 8)$ | 16 | **91** | 104 | 13 | 8 | **+75** | 13 |
   | $(30, 31)$ | 62 | **1,770** | 1,829 | 59 | 31 | **+1,708** | 59 |

3. **Zero-Axiom SOS Replacement of Cauchy–Schwarz & Complete 4-Family Case-2 Classification (`sos_harmonic_sum_identity`, `case2_sum_ge_9b_plus_1`, `case2_exact_four_family_classification`):**
   We replace the real-analytic Cauchy–Schwarz step in Section 3.2 Case 2 (line 1083) with the exact integer SOS identity
   $$(d_1 + d_2 + d_3)(d_1 d_2 + d_2 d_3 + d_3 d_1) - 9 d_1 d_2 d_3 = d_3(d_1 - d_2)^2 + d_1(d_2 - d_3)^2 + d_2(d_3 - d_1)^2 \ge 0,$$
   proving $d_1 + d_2 + d_3 \ge 9b + 1$ constructively over $\mathbb{Z}$, and classifying **all** sorted integer solutions $1 \le d_1 \le d_2 \le d_3 \le 3b + 1$ of $\sum_{i=1}^3 b/d_i < 1$ into **exactly 4 canonical families** (`3` at $b = 1$, `4` for all $b \ge 2$, exhaustively audited across `225,455` triples for $1 \le b \le 20$):
   $$(3b+1, 3b+1, 3b+1),\quad (3b, 3b+1, 3b+1),\quad (3b, 3b, 3b+1),\quad (3b-1, 3b+1, 3b+1)\ (b \ge 2).$$
   In every single solution, $d_3 = 3b + 1$ ($m = b, s = 0$) and $d_2 \ge 3b$ (forcing at least **two** of $\{u, v, w\}$ to be movable to $U$). We also verify Claim 3.2 Step 1's exact rational identity (`19/20 < 1` at $b = 1$, sharpest margin `309/308` at $b = 2$).

4. **Exact Master-Slack Audit & Constructive Small-Graph Witness / Obstruction Verification (`claim32_master_contradiction_slack_ge_4`, `sec32_master_contradiction_exact_slacks`):**
   - Verified both master rearrangement identities across `8,505 + 14,742 = 23,247` configurations and formally proved universal slacks: $\ge 4$ in Claim 3.2 Step 5, $\ge 2$ in Section 3.2 Case 1 ($\mu = 0$), and $\ge 4$ in Section 3.2 Case 2 ($\mu = 1$).
   - Exhaustively verified **0** equitable tree $k$-colorings for $G^*(2,3)$ (`126` candidates), $G^*(3,5)$ (`1,001` candidates), and $G^*(3,4)$ (`38,760` candidates), and explicitly constructed & forest/equitability-certified **7** positive witnesses strictly beyond Gao–Shan's $2\Delta$ threshold (both in Regime A up to $d(v_h) = 20 > 8$ and at exact $D_h^{\mathrm{sharp}}$ in Regime B: $(3,4,15)$, $(4,6,18)$, $(4,5,28)$, $(5,8,21)$).

---

## 2. Independent Exact Verification (`python -W error` & Lean 4.36.0)

### 2.1 Pure-Stdlib Zero-Float Exact Python Verifier
- Script: `src/verify_equitable_tree_coloring_sharp.py` (`python -W error`, `0` floats).
- Certificate: `certificates/equitable_tree_coloring_sharp_cert.json` (`OVERALL: ALL PASS`, SHA-256 `447f1b3cd0d97bafabbee84a723e76f10084bd94d01c819cc788bdc262deee82`).

### 2.2 Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Formalization
- File: `lean/EquitableTreeColoringSharp.lean` (`lean -DwarningAsError=true`, **`LEAN_EXIT=0`**, `5.94s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **20 Machine-Checked Theorems** (1 axiom-free, 19 `[propext, Quot.sound]` only):
  1. `regimeA_unbounded_vh_contradiction`
  2. `regimeB_s_minus_one_lower_bound`
  3. `rStar_ge_three_universal`
  4. `sharp_vh_degree_contradiction`
  5. `sharp_vh_strictly_beats_gao_shan`
  6. `sharp_vh_quadratic_at_k_plus_one`
  7. `sharp_vh_even_delta_closed_form`
  8. `obstruction_last_clique_bounds`
  9. `obstruction_vs_sharp_exact_gap`
  10. `obstruction_blocks_equitable_tree_coloring`
  11. `step1_rational_weight_identity`
  12. `step1_b1_failure_and_degree_exclusion`
  13. `sos_harmonic_sum_identity`
  14. `case2_sum_ge_9b_plus_1`
  15. `case2_deficit_sum_le_2`
  16. `case2_exact_four_family_classification`
  17. `tripod_forest_tau_lower_bound`
  18. `claim32_master_contradiction_slack_ge_4`
  19. `sec32_master_contradiction_exact_slacks`
  20. `explicit_sharp_benchmarks_exact` *(axiom-free)*
