# Complete Empty-Core Least-Core & Pre-Least-Core Characterization, Sharp Deficit Bounds, and Nonempty-Core Nucleolus Caps for $S$-$T$ Transversal Games

- **Target Paper:** Pengfei Liu, Han Xiao, Qizhi Fang, *"The Core and the Nucleolus of $S$-$T$ Transversal Games"* (`arXiv:2611.41118`, November 2026)
- **Date:** 2026-12-02 (UTC)
- **Verifier:** [`src/verify_st_transversal_empty_core_sharp.py`](src/verify_st_transversal_empty_core_sharp.py) (`python -W error`, pure-stdlib zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`, SHA-256 `0117399c8110afc0081abde85b6de7d1f8f2d951bee041ec9a6fac1d526b800d`)
- **Formalization:** [`lean/STTransversalEmptyCoreSharp.lean`](lean/STTransversalEmptyCoreSharp.lean) (Lean 4.36.0, zero external dependencies, `-DwarningAsError=true`, `14/14` theorems, `2/14` zero-axiom, `1/14` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## 1. Executive Summary

Liu–Xiao–Fang (`arXiv:2611.41118`) completely characterize the **nonempty core** ($k = \rho$, where $\rho = \min_{\mathcal{W}} |D(\mathcal{W})|/|\mathcal{W}|$ is the fractional $S$-$T$ packing number and $k = \lfloor \rho \rfloor$) and compute the nucleolus in polynomial time **only when the core is nonempty** ($\rho \in \mathbb{Z}_{>0}$), leaving the **empty-core regime** ($\rho > k = \lfloor \rho \rfloor \ge 1$) explicitly open.

We unconditionally resolve the empty-core least-core and pre-least-core problem and establish four families of sharp structural theorems:

1. **Exact Empty-Core Least-Core = Pre-Least-Core Theorem (Theorem 1):** Whenever $\rho > k = \lfloor \rho \rfloor \ge 1$, the least-core and pre-least-core coincide unconditionally—**with or without individual rationality $x \ge 0$**—with exact value and polytope:
   $$\varepsilon_1 = \varepsilon_1^{\mathrm{pre}} = k\left(\frac{k}{\rho} - 1\right) = -\frac{k(\rho - k)}{\rho} \in (-1, 0), \qquad \mathcal{PL}_1 = X_1 = \frac{k}{\rho} Y^* = \operatorname{conv}\left\{\frac{k}{|D(\mathcal{W})|}\chi^{D(\mathcal{W})} : |D(\mathcal{W})| = \rho|\mathcal{W}|\right\}.$$
   The proof applies **Edmonds' matroid intersection polytope integrality** to the dual $k$-union graphic matroids $\mathcal{M}_S^* = (M(H_S)^k)^*$ and $\mathcal{M}_T^* = (M(H_T)^k)^*$ and analyzes the exact **normal cone** at the strictly interior weight vector $w_0 = (1 - k/\rho)\mathbf{1}_E \in (0,1)^E$: every dual rank tight subset $A \subseteq E$ satisfies
   $$q k (|A \cap D(\mathcal{W})| + |A \setminus D(\mathcal{W})|) + p |(E \setminus A) \cap D(\mathcal{W})| - p k |\mathcal{W}| = (q k |D(\mathcal{W})| - p k |\mathcal{W}|) + q k |A \setminus D(\mathcal{W})| + (p - q k) |(E \setminus A) \cap D(\mathcal{W})| \ge 0,$$
   with equality **if and only if** $|D(\mathcal{W})| = \rho|\mathcal{W}|$ and $A = D(\mathcal{W})$! Consequences:
   - Exact polynomial-time membership in $\mathcal{PL}_1 = X_1$ via **one weighted matroid intersection** ($x(B) \ge k/\rho$ for every common basis $B$ of $M(H_S)^k$ and $M(H_T)^k$).
   - Exact closed-form empty-core **nucleolus** $\eta = \eta^{\mathrm{pre}} = \frac{k}{|D(\mathcal{W})|}\chi^{D(\mathcal{W})}$ whenever the tight-support family $Y^*$ is a singleton.
2. **Sharp Two-Sided Empty-Core Deficit Bounds & Graph-Order Bound (Theorems 2–3):** Writing $\rho = p/q = (qk + r)/q$ in lowest terms ($q \ge 2$, $1 \le r \le q-1$),
   $$-1 < -\frac{n-2}{n-1} < -\frac{k(q-1)}{qk + q - 1} \le \varepsilon_1 = -\frac{kr}{qk + r} \le -\frac{k}{qk + 1} < 0,$$
   where $q \le d \le n - 1$ for any $n$-vertex $S$-$T$ transversal graph.
3. **Lowest-Terms Tight-Support Divisibility & Strict Payoff Cap (Theorem 4):** For every tight subpartition $\mathcal{W}$ achieving $\rho = p/q$ ($\gcd(p, q) = 1$), $q \mid |\mathcal{W}|$, $p \mid |D(\mathcal{W})|$, and $|D(\mathcal{W})| \ge p = q\rho$. Hence every extreme least-core allocation satisfies $x_e \le k/p < 1/q \le 1/2$ unconditionally.
4. **Nonempty-Core Active-Block Divisibility & Second-Stage Nucleolus Caps (Theorems 5–6):** When the core is nonempty ($k = \rho$), every active principal-partition block $Q$ satisfies $k \mid |Q|$ and $|Q| \ge k$, yielding the explicit second-stage nucleolus bound $\varepsilon_2 \le \frac{2}{b_S + b_T}$ (sharp on `ex:prism` with $\varepsilon_2 = 1/6$) and the root-component triangular level bound $k \ell(\ell+1) \le 2\sum_e h_e$.

---

## 2. Exact Zero-Float Verification Summary

Executed via `python -W error contributions/2026-12-02_st_transversal_empty_core_sharp/src/verify_st_transversal_empty_core_sharp.py`:

| Check | Scope | Result |
|---|---|---|
| **Check 1** | Exact $2^m$ cutting-plane rational LP on 8 games (5 empty-core incl. non-singleton 2-side games `DoubleWheel_5_3` ($m=8, \rho=5/3, k=1, \varepsilon_1=-2/5$) & `DoublePrism_7_3` ($m=10, \rho=7/3, k=2, \varepsilon_1=-2/7$), plus 3 nonempty-core incl. `Paper_K22` & `Paper_Prism`) verifying $\mathcal{PL}_1 = X_1 = \frac{k}{\rho} Y^*$ with and without $x \ge 0$ | **PASS** |
| **Check 2** | Exhaustive $2^m$ dual-matroid rank check on all 5 empty-core games confirming exact normal-cone equality set at $w_0 = (1-k/\rho)\mathbf{1}_E$ equals $\{D(\mathcal{W}) : |D(\mathcal{W})| = \rho|\mathcal{W}|\}$ | **PASS** |
| **Check 3** | Exact $\mathbb{Q}$ verification of two-sided deficit bounds & strict $> -1$ / $> -(n-2)/(n-1)$ bounds across `5,970` $(k, q, r)$ triples | **PASS** |
| **Check 4** | Lowest-terms divisibility ($q \mid |\mathcal{W}|$, $p \mid |D(\mathcal{W})|$, $|D(\mathcal{W})| \ge p$) and strict $x_e < 1/q \le 1/2$ cap | **PASS** |
| **Check 5** | Nonempty-core active-block divisibility $k \mid |Q|$, Paper `ex:prism` $\varepsilon_2 = 1/6$, and triangular root-component bound | **PASS** |

- **Certificate:** [`certificates/st_transversal_empty_core_sharp_cert.json`](certificates/st_transversal_empty_core_sharp_cert.json)
- **SHA-256:** `0117399c8110afc0081abde85b6de7d1f8f2d951bee041ec9a6fac1d526b800d`

---

## 3. Lean 4.36.0 Formalization (`14/14` Theorems, `0 Classical.choice`)

Compiled with `lean -DwarningAsError=true contributions/2026-12-02_st_transversal_empty_core_sharp/lean/STTransversalEmptyCoreSharp.lean` (`LEAN_EXIT=0`, `9.15s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):

1. `scaled_dual_coalition_lower_bound` (0 axioms)
2. `convex_combination_upper_bound_free_sign` (`[propext, Quot.sound]`)
3. `normal_cone_interior_point_box_slack` (`[propext, Quot.sound]`)
4. `normal_cone_dual_rank_slack_identity` (`[propext, Quot.sound]`)
5. `empty_core_deficit_strict_bounds` (`[propext, Quot.sound]`)
6. `empty_core_deficit_gt_neg_one` (`[propext, Quot.sound]`)
7. `empty_core_deficit_graph_order_bound` (`[propext, Quot.sound]`)
8. `lowest_terms_tight_support_divisibility` (`[propext, Quot.sound]`)
9. `empty_core_vertex_payoff_strict_half_cap` (`[propext, Quot.sound]`)
10. `nonempty_core_active_block_divisibility` (`[propext, Quot.sound]`)
11. `nonempty_core_eps2_block_count_cap` (`[propext, Quot.sound]`)
12. `nonempty_core_root_component_triangular_cap` (`[propext, Quot.sound]`)
13. `double_wheel_5_3_exact_kernel` (`[propext]` — exhaustive in-kernel verification of all 256 subsets of `DoubleWheel_5_3`)
14. `paper_prism_and_double_prism_kernel` (0 axioms)
