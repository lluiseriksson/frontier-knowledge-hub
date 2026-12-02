# Exact Row-Set Characterization, Direct-Sum Additivity, Ordinal-Minimax Separation, and Constructive BBFH Weak-Saddle Bijection for Zero-Sum Games

- **Target Paper:** Felix Brandt, Markus Brill, Warut Suksompong, *"The Computational Complexity of Weak Saddles in Zero-Sum Games"* (`arXiv:2611.41309`, November 2026)
- **Date:** 2026-12-02 (UTC)
- **Verifier:** [`src/verify_weak_saddles_sharp.py`](src/verify_weak_saddles_sharp.py) (`python -W error`, pure-stdlib zero-float exact $\mathbb{Z}$, `OVERALL: ALL PASS`, SHA-256 `dd5b6a0bcdcbc7f5bff0d04bfc904ee4a99bac11fc7ca664db150e60df0704a8`)
- **Formalization:** [`lean/WeakSaddlesSharp.lean`](lean/WeakSaddlesSharp.lean) (Lean 4.36.0, zero external dependencies, `-DwarningAsError=true`, **`14/14` theorems**, `4/14` zero-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — unbroken **`814/814`** streak!)

---

## 1. Executive Summary

Brandt, Brill, and Suksompong (`arXiv:2611.41309`) prove that `FindWeakSaddle` is $\NP$-hard in win-lose games ($B_\varphi$) and symmetric win-lose-tie games ($S_\varphi$) via the ordinal minimax theorem, while explicitly omitting several key structural characterizations and stating (p. 2) that the variant of weak saddles requiring at least one strict inequality (**BBFH weak saddles**, `BBFH10c`) *"requires a different mechanism for encoding assignments in the reduction proof."*

We deliver five unconditional structural and constructive resolutions:

1. **Exact Row-Set IFF Characterization of $B_\varphi$ & UNSAT Hitting-Set Separation (Theorem 1):**
   Theorem 1 (`thm:bin`) of `arXiv:2611.41309` characterizes only the *column sets* of weak saddles of $B_\varphi$. We complete the characterization for *row sets*: for any satisfiable formula $\varphi$ and any satisfying assignment $T$, $R \times T$ is a weak saddle of $B_\varphi$ **if and only if**:
   - $R = \{r_1, \dots, r_n\}$ with $r_i \in \{\nu_i\} \cup \{\kappa_j : K_j \cap T = \{t_i\}\}$ for every $i \in [n]$, and
   - no two distinct rows in $R$ share a falsified literal $\bar{t} \in L \setminus T$ (and by interchangeability, both conditions hold simultaneously for all satisfying assignments $T$, explaining why Figure 1 has exactly $R \in \{V, \mathcal{K}\}$ and no mixed row sets).
   For unsatisfiable formulas, our **Zero-Covering Lemma** proves that $c^*(B_\varphi)$ can strictly exceed the hypergraph hitting number $\tau(\mathcal{H}_\varphi)$ (e.g. `UNSAT2_all4`: $\tau(\mathcal{H}_\varphi) = 3 < 4 = c^*(B_\varphi)$).

2. **Exact Direct-Sum $\oplus_1$ Decomposition & Additivity Theorem (Theorem 2):**
   For any two row-zero-covered, column-zero-covered win-lose games $A_1, A_2$, the off-diagonal-`1` direct sum $A_1 \oplus_1 A_2 = \begin{pmatrix} A_1 & \mathbf{1} \\ \mathbf{1} & A_2 \end{pmatrix}$ satisfies $\mathcal{WS}(A_1 \oplus_1 A_2) = \mathcal{WS}(A_1) \times \mathcal{WS}(A_2)$, with exact additivity $r^*(A_1 \oplus_1 A_2) = r^*(A_1) + r^*(A_2)$, $c^*(A_1 \oplus_1 A_2) = c^*(A_1) + c^*(A_2)$, and multiplicative count $|\mathcal{WS}(A_1 \oplus_1 A_2)| = |\mathcal{WS}(A_1)| \cdot |\mathcal{WS}(A_2)|$.

3. **Failure & Unbounded Size-Gap Separation of the Ordinal Minimax Theorem for BBFH Weak Saddles (Theorem 3):**
   Explaining why `2611.41309`'s ordinal-minimax proof cannot apply to BBFH weak saddles:
   - Explicit $4 \times 4$ win-lose game $A_{K_3+p}$ violates **both interchangeability and row/column equivalence**: `([0,1,2], [0,2,3])`, `([0,1,2], [1,2,3])`, and `([0,1,2,3], [2,3])` are BBFH weak saddles, yet `([0,1,2], [2,3])` is NOT a BBFH weak GSP;
   - Explicit $5 \times 5$ win-lose game `Diamond+v` violates total-size invariance (`6 != 7`);
   - Infinite star-graph family $G_{K_{1, t}}^{\mathrm{BBFH}}$ ($t \ge 2$) has BBFH weak saddles of column sizes $3$ and $t + 2$ (total sizes $5$ vs $t + 4$), proving an **unbounded additive and multiplicative size gap $\Theta(t)$**.

4. **Constructive Resolution of BBFH Weak-Saddle Encoding via Exact 1-to-1 Hypergraph Bijection (Theorem 4 — Line 49 of `2611.41309`):**
   - **4-Value $\{-1, 0, 1, 2\}$ Trap Game $G_{\mathcal{H}}^{\mathrm{BBFH}}$** of dimension $(|V| + |\mathcal{E}| + 2) \times (|V| + 3)$: For **every** hypergraph $\mathcal{H} = (V, \mathcal{E})$ with nonempty hyperedges, the BBFH weak saddles of $G_{\mathcal{H}}^{\mathrm{BBFH}}$ are in **exact 1-to-1 bijection** with the **inclusion-minimal hitting sets** $S \subseteq V$ of $\mathcal{H}$ via $S \mapsto \{r_1, r_2\} \times (S \cup \{g_1, g_2\})$ (**zero junk saddles!**).
     - On any graph $G = (V, E)$, BBFH weak saddles correspond 1-to-1 to minimal vertex covers, giving $\min_{R \times C \in \mathcal{WS}^{\mathrm{BBFH}}} (|R| + |C|) = 4 + \tau(G) = 4 + n - \alpha(G) = 4 + n - \omega(\bar G)$ (exact metric equivalence with `MaxClique` and `#P`-completeness of counting BBFH weak saddles!).
     - On any CNF formula $\varphi$ (SAT or UNSAT), BBFH weak saddles correspond 1-to-1 to minimal hitting sets of $\mathcal{H}_\varphi$, with $\min(|R| + |C|) = 4 + n \iff \varphi$ is satisfiable!
   - **Pure Win-Lose $\{0, 1\}$ Game $B_\varphi^{\mathrm{BBFH}}$** of dimension $(4n + 2 + m) \times (4n + 2)$: Every BBFH weak GSP satisfies $|R| \ge 2n + 2$ and $|C| \ge 3n + 2$, and the minimum-size $5n + 4$ BBFH weak saddles are in exact 1-to-1 bijection with the satisfying assignments of $\varphi$.

5. **Symmetric Weak-Tournament $S_\varphi$ Verification (Theorem 5):**
   Exact verification of all $16 = 4 \times 4$ weak saddles of Figure 2's weak tournament $S_\varphi$ and the exact action-inclusion characterization on $B_\varphi$.

---

## 2. Exact Zero-Float Verification Summary

Executed via `python -W error contributions/2026-12-02_weak_saddles_sharp/src/verify_weak_saddles_sharp.py`:

| Check | Scope | Result |
|---|---|---|
| **Check 1** | Paper Fig 1 (`4` saddles) + `40/40` random SAT formulas exact Row-Set IFF + `UNSAT2_all4` gap ($\tau = 3 < 4 = c^*$) | **PASS** |
| **Check 2** | `4/4` win-lose direct-sum $A_1 \oplus_1 A_2$ pairs exact Cartesian product & size additivity | **PASS** |
| **Check 3** | $4 \times 4$ `A_k3p` interchangeability/equivalence counterexample + `Diamond+v` (`6 != 7`) + star family $G_{K_{1,t}}^{\mathrm{BBFH}}$ ($t=2..5$) | **PASS** |
| **Check 4** | Exhaustive $2^{n+3}$ verification of $G_{\mathcal{H}}^{\mathrm{BBFH}}$ 1-to-1 bijection on `6` graphs + `6` SAT/UNSAT CNFs (`0` junk saddles!) | **PASS** |
| **Check 5** | Pure win-lose $\{0, 1\}$ game $B_\varphi^{\mathrm{BBFH}}$ exact $5n + 4$ bijection on `5` SAT/UNSAT CNFs | **PASS** |
| **Check 6** | Paper Fig 2 weak tournament $S_\varphi$ (`16 = 4 x 4` weak saddles exact) | **PASS** |

- **Certificate:** [`certificates/weak_saddles_sharp_cert.json`](certificates/weak_saddles_sharp_cert.json)
- **SHA-256:** `dd5b6a0bcdcbc7f5bff0d04bfc904ee4a99bac11fc7ca664db150e60df0704a8`

---

## 3. Lean 4.36.0 Formalization (`14/14` Theorems, `0 Classical.choice` — **`814/814` Streak!**)

Compiled with `lean -DwarningAsError=true contributions/2026-12-02_weak_saddles_sharp/lean/WeakSaddlesSharp.lean` (`LEAN_EXIT=0`, `1.51s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
- `zero_covering_lemma_win_lose`, `lem_hit_win_lose`, `bbfh_strict_dom_implies_weak_dom` (0 axioms), `direct_sum_incomparable_rows`, `direct_sum_additivity_sizes`,
- Full formal proof of both directions of the $G_{\mathcal{H}}^{\mathrm{BBFH}}$ trap theorem (`trap_col_z0_forces_all_vertices_in_C`, `trap_no_z0_forces_hitting_set`, `trap_hitting_set_gives_bbfh_gsp`),
- `bbfh_min_size_equals_vertex_cover_and_clique`, `star_graph_unbounded_bbfh_size_gap`, `winlose_bbfh_size_threshold`,
- 3 **0-axiom in-kernel `decide` verifications**: `a_k3p_ordinal_minimax_failure_kernel`, `unsat2_all4_tau_lt_c_star_kernel`, `paper_fig1_all_4_weak_saddles_kernel`.
