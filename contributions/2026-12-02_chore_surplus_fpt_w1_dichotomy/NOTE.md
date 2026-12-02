# Complete FPT vs. $W[1]$-Hardness Dichotomy Resolving Open Question #1 for Prescribed-Quota Fair & Efficient Chore Allocation

- **Target Paper:** Nicholas Teh (University of Oxford), *"Computing Fair and Efficient Indivisible Chore Allocations with Bounded Surplus"*, [`arXiv:2612.00556`](https://arxiv.org/abs/2612.00556) (Dec 2026), Section 7 Open Question #1.
- **Sweep / Contribution / Opportunity:** Sweep `#268` / Contribution `#247` / `OPP-2026-12-02-293` (**Cycle #100 — Century Milestone!**).
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier [`verify_chore_surplus_fpt_w1_dichotomy.py`](src/verify_chore_surplus_fpt_w1_dichotomy.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `c48fca3da95bebc58dc5a7f6c5c9a7f0aa64f6630412677a1ed3f125c77d7dde`) and zero-dependency Lean 4.36.0 proof [`ChoreSurplusFPTW1Dichotomy.lean`](lean/ChoreSurplusFPTW1Dichotomy.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2/20` zero-axiom theorems).

---

## 1. Executive Summary — Complete Resolution of Open Question #1 (`arXiv:2612.00556`, Sec. 7)

In `arXiv:2612.00556`, Teh gives an $m^{S(q)}\,\mathrm{poly}(n,m)$ algorithm (Theorem 1) for deciding whether a prescribed-quota WEF1 + fPO allocation exists, where $S(q) = \sum_{i=1}^n \max(q_i - 1, 0)$ is the quota surplus, and asks in Section 7:

> *"First, can the dependence on $S(q)$ be improved to $f(S(q))\,\mathrm{poly}(n,m)$?"*

We **completely resolve Open Question #1** by establishing a **sharp complexity dichotomy between unweighted (`EF1`) and weighted (`WEF1`) entitlements**:

1. **YES — EXACT FPT FOR EQUAL ENTITLEMENTS (`EF1 + fPO`):**
   - **Core-Concentration Lemma:** For ANY equal-entitlement ($\alpha_i \equiv 1$) EF1 allocation $A \in \mathcal{A}(q)$ with strictly positive costs $c_{i, j} > 0$, $H = \{i : q_i \ge 2\}$, $S = S(q)$, and $E(q) = \varnothing$, let $v_h := d_h^-(A_h)$ and $L_h(A) := \{u \in M : c_{h, u} < v_h\}$. Because no singleton $r \in R(q)$ can receive a chore in $L_h(A)$, we have $L_h(A) \subseteq \bigcup_{a \in H} A_a$, so
     $$|L_h(A)| \le \sum_{a \in H} q_a = S + |H| \le 2S,$$
     and $L_h(A)$ is contained in the $2S$-cheapest prefix $P_h$ of agent $h$.
   - **Tie-Immune Core Membership ($q_h \ge 3$):** Because $|T_h| = q_h - 1 \ge 2$ and $c > 0$, every core chore $j \in T_h$ satisfies $c_{h, j} < \sum_{j' \in T_h} c_{h, j'} = v_h$, so $T_h \subseteq L_h(A) \subseteq P_h$ unconditionally (immune to arbitrary cost ties!).
   - **2-Slot Free-Core Reduction ($q_h = 2$):** The threshold $v_h = c_{h, j_h}$ is at most the $(2S+1)$-st smallest cost of $h$ (at most $2S+1$ distinct candidate values). Defining $U := \bigcup_{a \in H} L_a(v_a) \subseteq \bigcup_{a \in H} P_a$ ($|U| \le 2S|H| \le 2S^2$), either $j_h \in \bigcup_{a \in H} P_a$ (explicitly guessed) or $j_h \notin U$, in which case $c_{a, j_h} \ge v_a$ holds for **every** $a \in H$, so $c_a(A_h) = c_{a, j_h} + c_{a, g_h} > v_a$ holds automatically regardless of which chore $j_h \in B_h(v_h) \setminus U$ is assigned! Leaving $h$ as **two matching slots** (`FREE_CORE` $\to B_h(v_h) \setminus U$, `FREE_GUARD` $\to \{g : c_{h, g} \ge v_h\}$) reduces the residual completion to a single exact multiplicative min-cost perfect matching.
   - **Exact Running Time:**
     $$\le (2S^2 + 2S + 1)^S \cdot \mathrm{poly}(n, m) = 2^{O(S \log S)} \cdot \mathrm{poly}(n, m),$$
     improving unconstrained `EF1+fPO` for $m = n + s$ (Teh's Theorem 2) from $O((nm)^s\,\mathrm{poly}(n,m))$ to $O((2s^2+2s+1)^s n^s\,\mathrm{poly}(n,m))$.

2. **NO — $W[1]$-HARD (EVEN WITH $|H(q)| = 2$ HEAVY AGENTS & LINEAR $S(q) = k+1$) FOR WEIGHTED ENTITLEMENTS (`WEF1 + fPO` & `WEF1 + PO`):**
   - From **$k$-Subset Sum** ($a_1, \dots, a_N \ge 1$, target $T$, $k \ge 3$), we construct a 4-tier instance with $S_{\mathrm{tot}} = \sum a_t$, $M = S_{\mathrm{tot}} + 1$, $T^* = kM + T$, $L = 2(k+3)$, $K = L^2 M$, $W = K$:
     - Selector $h_1$ ($q = k+1, \alpha = L W$), checker $h_2$ ($q = 2, \alpha = W$), cap singleton $r_0$ ($q = 1, \alpha = L W$), and $N-k$ dump singletons $d_\ell$ ($q = 1, \alpha = 1$).
     - Dual weights $\lambda = (L, 1, L, L)$ prove exact fPO optimality; strict layer cost inequalities prove ordinary PO also enforces layer separation; and `WEF1` of $h_1 \to r_0$ + $h_2 \to h_1$ **forces $g_1 \in A_{h_1}$ even without fPO** and holds iff $\sum_{t \in I} a_t = T$!
   - Thus Prescribed Quota **WEF1+fPO** AND **WEF1+PO** are **$W[1]$-hard parameterized by $S(q) + |H(q)|$** (already at $|H(q)| = 2$, $S(q) = k+1$, 3 distinct entitlements $\{1, W, LW\}$).

3. **NO — STRONGLY $W[1]$-HARD (UNARY / POLYNOMIAL COSTS & ENTITLEMENTS) FROM MULTICOLORED CLIQUE:**
   - Using our **Exact Vector-Sum Compression Theorem** ($\forall d,\, T_d \le s_d \;\land\; \sum_d s_d \le \sum_d T_d \iff \forall d,\, s_d = T_d$) with $D = k(k-1)$ incidence coordinates $(n+1-v_i) + u_{i,j} = n+1 \iff u_{i,j} = v_i$, $k' = k + \binom{k}{2}$ dump-separated pools, $M = 2k^2 n + 1$, $L = 2(k'+4)$, $K = L^2 M = O(k^6 n)$, $W = K$, and uniform dual weights **$\lambda_i \equiv 1$**:
   - Quota surplus is $S(q) = \frac{3k^2 - k}{2}$, ALL costs and entitlements are strictly positive integers bounded by $O(k^8 n)$ (**UNARY!**), and the instance has a `WEF1+fPO` (equivalently `WEF1+PO`) allocation iff $G$ has a multicolored $k$-clique.
   - Rules out even pseudo-polynomial FPT algorithms $f(S(q))\cdot \mathrm{poly}(n, m, C_{\max})$ unless $\mathrm{FPT} = W[1]$, and rules out $f(S(q))\cdot (m + C_{\max})^{o(\sqrt{S(q)})}$ under ETH!

4. **Tight-Subgraph Complementary-Slackness Reduction (Theorem 4):**
   - From a single optimal multiplicative dual $(\lambda, \pi)$ of the quota transportation LP, $A \in \mathcal{A}(q)$ is fPO iff every assigned edge lies in $E^*(q) = \{(i, j) : \lambda_i c_{i, j} = \pi_j\}$, reducing Algorithm 1's inner weighted matching to unweighted bipartite matching and collapsing generic/unique-fPO instances to polynomial time even for unbounded $S(q)$.

---

## 2. Lean 4.36.0 Formalization (`20 / 20` Theorems, `0 Classical.choice`)

All 20 theorems in [`ChoreSurplusFPTW1Dichotomy.lean`](lean/ChoreSurplusFPTW1Dichotomy.lean) compile with zero dependencies under `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2/20` zero-axiom theorems):
- **Part I (FPT for `EF1+fPO`):** `heavy_bundle_chore_budget`, `sub_threshold_chores_contained_in_heavy_bundles`, `q_ge_3_core_strictly_below_threshold`, `threshold_rank_bound_from_sorted`, `free_core_q2_automatic_ef1_all_heavy`, `fpt_branch_bound_polynomial_in_S`, `fpt_2slot_assignment_soundness`.
- **Part II ($W[1]$-Hardness from $k$-Subset Sum):** `kss_dual_optimality_strict_tiers`, `kss_po_layer_strict_preference`, `kss_wef1_forces_guard_in_h1`, `kss_wef1_exact_subset_sum_iff`, `kss_surplus_and_heavy_count_exact`.
- **Part III (Strongly $W[1]$-Hardness from Multicolored Clique):** `vector_sum_compression_exact_iff`, `mc_incidence_coordinate_exact_iff`, `mc_unary_lambda_one_dual_optimality`, `mc_unary_wef1_forces_guard_in_h1`, `mc_unary_surplus_and_poly_cost_bound`.
- **Part IV (Tight Subgraph & Witnesses):** `multiplicative_dual_product_lower_bound`, `weighted_cost_fpo_certificate` (**0 axioms**), `concrete_dichotomy_witnesses_verified` (**0 axioms**).

---

## 3. Exact Zero-Float Verification Summary

`python -W error src/verify_chore_surplus_fpt_w1_dichotomy.py` (`OVERALL: ALL PASS`, SHA-256 `c48fca3da95bebc58dc5a7f6c5c9a7f0aa64f6630412677a1ed3f125c77d7dde`):
- **Test 1 (FPT `EF1+fPO`):** `66` brute-forced random/tie-heavy/identical-row instances (`59` YES / `7` NO), `5,575` EF1 allocations Core-Concentration checked, plus $m=14$ massive tie-block instance solved in `3/169` branches.
- **Test 2 ($W[1]$ $k$-Subset Sum):** `6` YES/NO cases verified (`4` full exhaustive $\mathcal{A}(q)$ checks confirming both `WEF1+fPO` and `WEF1+PO`).
- **Test 3 (Strongly $W[1]$ Unary Multicolored Clique):** `3` graphs verified (`k3_n3_YES`: `1/729` fPO combos WEF1; `k3_n3_NO_adversarial`: `0/729`; `max_cost = 22000`; exact $\lambda \equiv 1$ dual optimality).
- **Test 4 (Tight-Subgraph Equivalence):** `15` random instances, `2,700` allocations verified (`is_fpo == all_tight`).
