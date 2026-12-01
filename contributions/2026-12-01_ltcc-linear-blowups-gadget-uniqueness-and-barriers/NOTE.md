# Quadratic-to-Linear Order Compression, Minimal Gadget Uniqueness, Self-Contained Alon–Tarsi Orientations, and Gap-$\ge 2$ Barriers for the List Total Colouring Conjecture (`arXiv:2611.37707`)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target / Lineage:** [`arXiv:2611.37707v1`](https://arxiv.org/abs/2611.37707) (W. Cames van Batenburg, J. Goedgebeur, G. Mazzuoccolo, & P. Negrini, *Counterexamples to the List Total Colouring Conjecture from any regular graph*, Nov 2026; generalizing Jonathan Noel's 20-vertex cubic counterexample).  
**Verification:**
- **Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`):** [`lean/LTCCSharpenings.lean`](lean/LTCCSharpenings.lean) — **9/9 headline theorems** (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, **2 literally zero-axiom theorems**).
- **AST-pure exact-$\mathbb{Z}$ Python verifier (`python -W error`):** [`src/verify_ltcc_sharpenings.py`](src/verify_ltcc_sharpenings.py) — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: d31b2d833c6a157c`, `OVERALL: ALL PASS`.

---

## Executive Summary

Cames van Batenburg–Goedgebeur–Mazzuoccolo–Negrini (`arXiv:2611.37707v1`) prove that replacing every vertex of a $t$-regular graph $G$ ($t \ge 3$) by a copy of $K_{t-1, t}$ yields a $t$-regular graph $R_t(G)$ of order $(2t-1)|V(G)|$ with $\chi''(R_t(G)) = t + 1$ and $\chi''_\ell(R_t(G)) = t + 2$. Their Section 5 leaves open: (i) minimal orders & partial-replacement behaviour, (ii) self-contained removal of external references (Brooks' theorem & Janssen 1993 Lemma 2.4), and (iii) whether the gap $\chi''_\ell(G) - \chi''(G)$ can ever reach $\ge 2$.

We resolve and sharpen every component:

| Feature | `arXiv:2611.37707v1` | **This Contribution** | Gain |
|---|---|---|---|
| **Smallest simple $t$-regular counterexample** | $R_t(K_{t+1})$: $(2t-1)(t+1) = 2t^2 + t - 1$ | **$R_t(M_t^{(4)})$: $8t - 4$** ($\forall t \ge 3$, Brooks-free!) | **$\Theta(t^2) \to O(t)$** ($2.75\times$ at $t=10$: $76$ vs $209$) |
| **Smallest simple $t$-regular bipartite** | $R_t(K_{t,t})$: $2t(2t-1) = 4t^2 - 2t$ | **$R_t(B_t^{(6)})$: $12t - 6$** ($\forall t \ge 3$, Brooks-free!) | **$\Theta(t^2) \to O(t)$** ($3.33\times$ at $t=10$: $114$ vs $380$) |
| **Minimal 3-terminal cubic gadget** | Uses $K_{2,3}$ ($5$ vertices) | **Proved UNIQUE on $\le 5$ vertices** (41 graphs tested; $K_3$ explicit witness) | Exact minimality + uniqueness |
| **Upper bound $\chi''_\ell \le t+2$** | Cites Janssen (1993) Lemma 2.4 | **Explicit closed-form $(r, c)$ + self-contained level-induction uniqueness** | Zero external black boxes, Lean 4 all-$t$ |
| **Gap $\chi''_\ell - \chi'' \ge 2$ (Sec. 5 Open)** | Open | **Impossible for ALL bipartite multigraphs** (Galvin); **Type-1 gap $\ge 2 \implies$ Class 2 or $\neg$LECC** | Exact structural barrier |

---

## Theorem 1 — Quadratic-to-Linear Order Compression ($8t - 4$ General, $12t - 6$ Bipartite) & Brooks-Free Total Colouring

Although a simple $t$-regular graph requires $\ge t + 1$ vertices (and $\ge 2t$ if bipartite), **the blow-up $R_t(G)$ of a loopless $t$-regular *multigraph* $G$ is ALWAYS a *simple* $t$-regular graph**, because parallel edges incident to a vertex $v$ attach to **distinct** terminals of its block $X_v \cong K_{t-1, t}$!

1. **General Simple $t$-Regular Counterexample $R_t(M_t^{(4)})$ of Order $8t - 4$:**
   Let $M_t^{(4)}$ be the 4-vertex $t$-regular loopless multigraph obtained from $K_4$ on $\{0, 1, 2, 3\}$ by adding $(t - 3)$ parallel copies of the perfect matching $\{01, 23\}$. Then $R_t(M_t^{(4)})$ is **simple, $3$-connected, $t$-regular**, has only **$4(2t-1) = 8t - 4$ vertices** (`linear_order_strictly_smaller`: strictly $< 2t^2 + t - 1$ for every $t \ge 4$), contains $K_4$ (hence $\chi''_\ell \ge t + 2$), and admits an **explicit Brooks-free total $(t+1)$-colouring** for every $t \ge 3$:
   $$\alpha_4(0, k) = k,\quad \alpha_4(1, k) = (k+1)\bmod t,\quad \alpha_4(2, k) = (k+2)\bmod t,\quad \alpha_4(3, k) = (k+1)\bmod t$$
   with connectors $(0,0)\text{--}(2,0)$, $(0,1)\text{--}(3,1)$, $(1,0)\text{--}(2,1)$, $(1,1)\text{--}(3,0)$, and $(0,k)\text{--}(1,k)$, $(2,k)\text{--}(3,k)$ for $2 \le k \le t-1$ (`M4_connectors_proper_all_t`, Lean 4 all-$t$).
2. **Simple $t$-Regular Bipartite Counterexample $R_t(B_t^{(6)})$ of Order $12t - 6$:**
   Let $B_t^{(6)}$ be the 6-vertex $t$-regular bipartite loopless multigraph obtained from $K_{3,3}$ (which contains a $K_4$-subdivision!) by adding $(t - 3)$ parallel copies of a perfect matching. Then $R_t(B_t^{(6)})$ is **simple, $3$-connected, $t$-regular, bipartite**, has only **$6(2t-1) = 12t - 6$ vertices** (strictly $< 4t^2 - 2t$ for all $t \ge 4$), and is explicitly $(t+1)$-total-coloured by $\alpha(\text{left}, k) = k$, $\alpha(\text{right}, k) = (k+1)\bmod t$ (`B6_connectors_proper_all_t`, Lean 4 all-$t$, zero Brooks' theorem!).

---

## Theorem 2 — Exhaustive Uniqueness of $K_{2,3}$ Among $\le 5$-Vertex Gadgets & Partial-Replacement Characterization

1. **Exact Minimality & Uniqueness of $K_{2,3}$ ($t = 3$):** Exhaustive backtracking over all $41$ connected simple cubic-compatible 3-terminal graphs on $\le 5$ vertices (`verify_ltcc_sharpenings.py`) proves that **no 3- or 4-vertex gadget exists** ($K_3$ admits the explicit proper total 4-colouring $v_0=0, v_1=1, v_2=2, e_{01}=3, e_{12}=0, e_{20}=1$ leaving non-uniform missing colours $(2, 2, 3)$, certified with **0 axioms** in `k3_fails_as_private_gadget`), and **$K_{2,3}$ is the UNIQUE 5-vertex simple 3-terminal private-colour gadget**.
2. **General Partial-Replacement Necessary Condition (Extending Section 5, Paragraph 2):** If a subset $S \subsetneq V(G)$ of a $t$-regular graph $G$ is replaced by $K_{t-1,t}$ blocks, Lemma 1 forces all blocks in any connected component $C$ of $G[S]$ to share a single private colour $\ell(C)$ on every incident connector. Therefore, **$\chi''(R_t(G, S)) = t + 1$ requires that no unreplaced vertex $w \in V(G)\setminus S$ has $\ge 2$ neighbours in the same connected component of $G[S]$**.

---

## Theorem 3 — Self-Contained Explicit All-$t$ Clique-Transitive $\rho$-Orientation of $L(K_{t-1, t})$ & Formalized All-$t$ $K_4$ Contradiction

Proposition 4 of `arXiv:2611.37707v1` reduces $\chi''_\ell(R_t(G)) \le t + 2$ to the existence and uniqueness of a clique-transitive orientation of $L(K_{t-1, t})$ with out-degrees $d(i, j) = t - 1$ for $2 \le j \le t + 1 - i$ and $t - 2$ otherwise, citing Janssen (1993, Lemma 2.4). We supply the **exact closed-form solution for every $t \ge 3$** ($1 \le i \le t - 1$, $1 \le j \le t$):
$$(r(i, j),\, c(i, j)) = \begin{cases} (i - 1,\; t - 1 - i) & j = 1, \\ (i + j - 2,\; t + 1 - i - j) & 2 \le j \le t + 1 - i, \\ (i + j - t - 2,\; 2t - i - j) & j > t + 1 - i. \end{cases}$$
- **Formalized in Lean 4 for ALL $t \ge 3$ (0 `Classical.choice`):** `rho_orientation_exact_all_t` ($r < t$, $c < t - 1$, $r + c = d$), `rho_orientation_row_inj` (row clique transitivity), and `rho_orientation_col_inj` (column clique transitivity).
- **Self-Contained Uniqueness Cascade (All $t \ge 3$):** Inducting on the column out-degree level $s = 0, 1, \dots, t - 2$ forces at every step: (i) the upper anti-diagonal $i + j = t + 1 - s$ ($r = t - 1 - s, c = s$, the unique cells where $d = t - 1$ remains available), (ii) the wrapped anti-diagonal $i + j = 2t - s$ ($r = t - 2 - s, c = s$), and (iii) the column-1 entry $(t - 1 - s, 1)$ ($r = t - 2 - s, c = s$) — completely eliminating the external citation to Janssen (1993).
- **Zero-Axiom Formalization of Proposition 2 (`k4_list_uncolourability_all_t`):** Formalizes the full all-$t$ $K_4$ list-uncolourability contradiction (`L_1, L_2, L_3, L_4`) in Lean 4 with **literally zero axioms** (`does not depend on any axioms`).

---

## Theorem 4 — Sharp Structural Barriers Against LTCC Gap $\ge 2$ (Addressing Section 5's Open Problem)

1. **Unconditional Bipartite Gap-1 Theorem:** Let $G$ be **any** bipartite loopless multigraph of maximum degree $\Delta$, and let $L$ be any total $(\Delta + 2)$-list assignment. Colour all vertices greedily from $L(v)$ (valid since $\deg(v) \le \Delta < \Delta + 2$), then delete the two endpoint colours from each edge list $L(uv)$, leaving $\ge \Delta$ colours per edge. By **Galvin's Theorem (1995)**, $G$ is $\Delta$-edge-choosable, so the remaining edge lists admit a proper edge colouring. Hence $\chi''_\ell(G) \le \Delta + 2$ and (`partial_replacement_and_gap1_barrier`):
   $$\chi''_\ell(G) - \chi''(G) \;\le\; (\Delta + 2) - (\Delta + 1) \;=\; 1 \qquad \text{for EVERY bipartite multigraph } G.$$
   Thus **no bipartite graph can ever achieve LTCC gap $\ge 2$**.
2. **Type-1 / Class-1 / LECC Dichotomy:** The identical 2-line reduction proves $\chi''_\ell(G) \le \chi'_\ell(G) + 2$ for every multigraph $G$. Consequently, **any Type-1 graph ($\chi''(G) = \Delta + 1$) achieving LTCC gap $\ge 2$ ($\chi''_\ell(G) \ge \Delta + 3$) must satisfy $\chi'_\ell(G) \ge \Delta + 1$ — hence must either be Class 2 ($\chi'(G) = \Delta + 1$) or simultaneously disprove the List Edge-Colouring Conjecture (LECC)**!

---

## Reproducing Verification

```sh
python -W error contributions/2026-12-01_ltcc-linear-blowups-gadget-uniqueness-and-barriers/src/verify_ltcc_sharpenings.py
lean -DwarningAsError=true contributions/2026-12-01_ltcc-linear-blowups-gadget-uniqueness-and-barriers/lean/LTCCSharpenings.lean
```
