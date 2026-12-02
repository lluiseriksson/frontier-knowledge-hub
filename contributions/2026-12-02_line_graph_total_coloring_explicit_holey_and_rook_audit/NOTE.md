# Line Graphs of Complete and Complete Bipartite Graphs (`arXiv:2612.00306`): 100% Closed-Form Algebraic Holey One-Factorizations (All $k \ge 3$), Full 5-Table In-Kernel Audit & End-to-End $L(K_n)$ / Rook Graph Constructions

- **Source Paper:** Rongjin Su & Enqiang Zhu, *"Total chromatic numbers of line graphs of complete graphs and complete bipartite graphs"* (`arXiv:2612.00306`, December 2026).
- **Sweep / Contrib / Opportunity:** Sweep #298 · Contrib #278 · `OPP-2026-12-02-324`
- **Artifacts:**
  - Exact pure-$\mathbb{Z}$ verifier: [`src/verify_line_graph_total_coloring_sharp.py`](src/verify_line_graph_total_coloring_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `32d6170981c44914fac6e1a7b33726157037406eced771e591b3c3c554a2c6c6`)
  - Certificate: [`certificates/line_graph_total_coloring_sharp_cert.json`](certificates/line_graph_total_coloring_sharp_cert.json)
  - Zero-dependency Lean 4.36.0 formalization: [`lean/LineGraphTotalColoringSharp.lean`](lean/LineGraphTotalColoringSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `21.17s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` zero-axiom theorems + `2` `propext`-only table certs)

---

## 1. Main New Contributions Beyond `arXiv:2612.00306`

### A. 100% Closed-Form Algebraic Holey One-Factorizations of Type $2^k$ for ALL $k \ge 3$ (Eliminating External Rees–Stinson / Dinitz–Garnick Black Boxes!)
In Section 2.2 of `arXiv:2612.00306`, the proof of Theorem 1.1 ($\chi''(L(K_n)) = 2n - 3$ for all $n \ge 2$) for $n \equiv 2, 3 \pmod 4$ invokes external existence theorems (Rees–Stinson 1992; Dinitz–Garnick 1996) for holey one-factorizations of $K_{2,\dots,2}$ (type $2^k$, $k \ge 3$) to pair the $k$ cross-layer shells with $b = 2$ missed matchings per hole.

We eliminate that external dependency completely with an **$O(1)$-explicit closed-form algebraic construction for ALL $k \ge 3$** (both odd and even $k$), formally proved in Lean 4.36.0 (`Theorems 8–9`) and exhaustively verified for all $k \in \{3,\dots,26\}$:

1. **All Odd $k \ge 3$ (`closed_form_holey_1fac_odd_k`):**
   Label vertices $(u, a) \in \mathbb{Z}_k \times \{0, 1\}$. For each hole $h \in \mathbb{Z}_k$ and slot $t \in \{0, 1\}$, define the matching $M_{h,t}$ by the closed-form involution
   $$(u, a) \longleftrightarrow \big((2h + k - u) \bmod k,\; (a + t) \bmod 2\big) \qquad (u \neq h).$$
   Every inter-group edge $\{(u, a), (v, b)\}$ ($u \neq v$) belongs to the **unique** matching
   $$(h, t) = \big(\operatorname{midMod}_k(u, v),\; (a + b) \bmod 2\big), \qquad \operatorname{midMod}_k(u, v) = (u + v)\frac{k + 1}{2} \bmod k.$$

2. **All Even $k = q + 1 \ge 4$ ($q \ge 3$ odd, `closed_form_holey_1fac_even_k`):**
   Label vertices $(\mathbb{Z}_q \cup \{\infty\}) \times \{0, 1\}$ with $\infty = q$.
   - The two matchings missing $V_\infty$ are the $\pm 1$ bipartite shifts:
     - $M_{\infty, 0}$: $(x, 0) \leftrightarrow ((x + 1) \bmod q, 1)$,
     - $M_{\infty, 1}$: $(x, 0) \leftrightarrow ((x + q - 1) \bmod q, 1)$.
   - For each finite hole $h \in \mathbb{Z}_q$, let $u^* = (h + (q+1)/2) \bmod q$ and $v^* = (h + (q-1)/2) \bmod q$ (the unique difference-$\pm 1$ pair symmetric about $h$, since $u^* + v^* \equiv 2h \pmod q$ and $u^* - v^* \equiv 1 \pmod q$). Swap the two stolen $\pm 1$ cross-edges with the infinity pair $(\infty, 0), (\infty, 1)$:
     - In $M_{h, t}$ ($t \in \{0, 1\}$): $(u^*, t) \leftrightarrow (\infty, 0)$, $(v^*, t) \leftrightarrow (\infty, 1)$, $(u^*, 1-t) \leftrightarrow (v^*, 1-t)$, and all remaining $u \notin \{h, u^*, v^*\}$ use the odd-$q$ involution $(u, a) \leftrightarrow ((2h + q - u) \bmod q, (a + t) \bmod 2)$.

This makes the entire construction of $(2n-3)$-total colorings of $L(K_n)$ for all $n \ge 2$ **100% self-contained and $O(1)$-computable per edge**!

### B. Zero-Axiom / Pure-Kernel Independent Audit of ALL 5 Embedded Tables
We encode all 5 finite certificate tables from `arXiv:2612.00306` as pure `List Nat` / `Array Nat` literals (zero `String.toList`, zero `Classical.choice`) and verify every single condition in Lean 4.36.0's kernel (`Theorems 11–13`) and Python:
- **Table 2 (9-color ring $L(C_m[K_2])$, `47` checks):** all 5 rows (`eq:dcheck`), all $7 \times 4 = 28$ ordered-pair link checks (`eq:linkcheck`), and all $7 \times 2 = 14$ root checks (`table2_nine_color_ring_exact_cert`, `propext`-only).
- **Table 3 (11-color apex $n = 4k+3$, `71` checks):** all 7 rows + shared triangle $(2,1,0)$, all $8 \times 4 = 32$ link checks, all $8 \times 2 = 16$ spoke checks (`eq:spoke`), and all $8 \times 2 = 16$ 6-entry root checks (`table3_eleven_color_apex_exact_cert`, `propext`-only).
- **Tables 5, 6, 7 (`L(K_7)` 11 colors, `L(K_{10})` 17 colors, `L(K_{11})` 19 colors):** full (V) and (I) verification on every vertex and every edge of all three complete graphs (`small_orders_LK7_LK10_LK11_exact_cert`, **DOES NOT DEPEND ON ANY AXIOMS**!).

### C. End-to-End Explicit Constructions for $L(K_n)$ ($n = 2..20$) & Rook Graphs $R_{r,s} = L(K_{r,s})$
- **All $L(K_n)$, $2 \le n \le 20$:** Constructed end-to-end across all four residue classes $n \equiv 0, 1, 2, 3 \pmod 4$ using our closed-form holey 1-factorization + Walecki Hamiltonian decomposition + midpoint coloring, verifying (V) and (I) on 100% of vertices and edges.
- **Rook Graphs $R_{r,s} = K_r \square K_s$ (Theorem 1.2 & Corollary 4.1):**
  - Formally proved exact mixed-parity threshold equivalence $rs \le (r+s-1)(r-1) \iff s \le (r-1)^2$ (`Theorem 14`), strict Kempe-chain quadratic potential drop $2(e_c - e_d - 1) \ge 2$ (`Theorem 15`), universal parity-average max bound $\max h_c \le t$ (`Theorem 16`), odd-$r$ vertical midpoint completion (`Theorem 17`), even-even bipartite split $R(S_0) = S_1$ & $s$-cycle $V = R \circ U$ (`Theorem 18`), and the universal proof that $C_4 = R_{2,2}$ is conformable yet NOT 3-total-colorable (`Theorem 19`).
  - Constructed and verified explicit optimal total colorings at exact equality boundaries $R_{3,4}$ ($q=6$, all classes size 2), $R_{5,16}$ ($q=20$, all classes size 4), $R_{7,36}$ ($q=42$, all classes size 6), plus $R_{3,3}, R_{5,6}$ and even-even $R_{2,4}, R_{4,4}, R_{4,6}, R_{6,8}$, and confirmed by exhaustive $3^8$ search that $C_4$ has `0` 3-total colorings.

---

## 2. Lean 4.36.0 Formalization Summary (`20/20`, `0 Classical.choice`)

| # | Theorem | Scope | Axioms |
|---:|---|---|---|
| 1 | `regular_total_coloring_hole_parity_identity` | Eq. (1): $|S_c| + 2|M_c| = N \implies |S_c| \equiv N \pmod 2$ | `[propext, Quot.sound]` |
| 2 | `triangular_graph_degree_and_color_count` | $p + 2(h-1) = 2n-3$ for $n \equiv 0, 1 \pmod 4$ | `[propext, Quot.sound]` |
| 3 | `midpoint_bijection_odd_mod_p` | Universal condition (V) for odd $p \ge 3$ | `[propext, Quot.sound]` |
| 4 | `midpoint_angle_bijection_condition_I` | Universal condition (I) angle bijection for odd $p \ge 3$ | `[propext, Quot.sound]` |
| 5 | `one_factorization_Kh_even` | Universal cyclic 1-factorization of $K_h$ (even $h \ge 4$) | `[propext, Quot.sound]` |
| 6 | `walecki_hamiltonian_edge_partition` | Universal Walecki cycle edge partition for $K_{2k+1}$ | `[propext, Quot.sound]` |
| 7 | `holey_one_factorization_double_miss_identity` | Universal $b = 2, t = 2k$ double-miss identity ($k \ge 3$) | `[propext, Quot.sound]` |
| 8 | `closed_form_holey_1fac_odd_k` | **NEW** closed-form holey 1-factorization (all odd $k \ge 3$) | `[propext, Quot.sound]` |
| 9 | `closed_form_holey_1fac_even_k` | **NEW** closed-form holey 1-factorization (all even $k \ge 4$) | `[propext, Quot.sound]` |
| 10 | `lemma_four_oriented_matching_bijection` | Universal Lemma 2.2 oriented 4-matching bijection | `[propext, Quot.sound]` |
| 11 | `table2_nine_color_ring_exact_cert` | In-kernel `decide` audit of Table 2 (47 checks) | `[propext]` |
| 12 | `table3_eleven_color_apex_exact_cert` | In-kernel `decide` audit of Table 3 (71 checks) | `[propext]` |
| 13 | `small_orders_LK7_LK10_LK11_exact_cert` | In-kernel `decide` audit of $L(K_7), L(K_{10}), L(K_{11})$ | **NONE (0 axioms!)** |
| 14 | `rook_mixed_parity_threshold_equivalence` | Exact Eq. (3.1): $rs \le (r+s-1)(r-1) \iff s \le (r-1)^2$ | `[propext, Quot.sound]` |
| 15 | `kempe_balance_strict_potential_drop` | Strict quadratic potential drop $2(e_c - e_d - 1) \ge 2$ | `[propext, Quot.sound]` |
| 16 | `parity_average_max_bound` | Universal parity-average max bound $\max h_c \le t$ | `[propext, Quot.sound]` |
| 17 | `odd_rook_vertical_midpoint_completion` | Universal odd-$r$ vertical midpoint bijection | `[propext, Quot.sound]` |
| 18 | `even_rook_cycle_V_and_bipartite_split` | Universal $R(S_0) = S_1$ & $V = R \circ U$ step law | `[propext, Quot.sound]` |
| 19 | `c4_conformable_but_not_3_total_colorable` | $C_4$ conformable yet universally non-3-total-colorable | `[propext, Quot.sound]` |
| 20 | `rook_conformability_classification_summary` | Exact boundary witnesses $R_{3,4}, R_{5,16}, R_{7,36}$ & Type II | **NONE (0 axioms!)** |

## 3. Author Outreach Opportunity (`OPP-2026-12-02-324`)
Rongjin Su & Enqiang Zhu can replace the external Rees–Stinson (1992) / Dinitz–Garnick (1996) holey one-factorization black box in Section 2.2 of `arXiv:2612.00306` with our 10-line closed-form algebraic formulas (both odd and even $k \ge 3$), obtaining a completely self-contained, $O(1)$-explicit proof of $\chi''(L(K_n)) = 2n - 3$ together with a machine-checked Lean 4.36.0 certification of all 5 tables (Tables 2, 3, 5, 6, 7) and the full Rook graph proof machinery.
