# Proper Edge-Weightings of Bipartite Multigraphs: Universal 2-Weight Odd-Multi-Cactus Impossibility, Exact $\{0,1\}$-Path Dichotomy, and Infinite $\{-1,+1\}$-Obstruction Families (`arXiv:2611.41853v1`)

- **License:** CC-BY-4.0 (note), MIT (code and Lean 4 kernel).
- **Author:** Lluis Eriksson (`editor@airr.science`).
- **Target Paper:** Péter Madarasi & Márton Szeidemann, *Proper edge-weightings of bipartite multigraphs*, [`arXiv:2611.41853v1`](https://arxiv.org/abs/2611.41853v1) (2026).

---

## 1. Executive Summary & Honest Scope

Madarasi & Szeidemann (`arXiv:2611.41853v1`) give a structural characterization of connected bipartite multigraphs admitting a proper $\{a,b\}$-edge-weighting whenever **$ab(a+b) \neq 0$**: a connected bipartite multigraph fails $\{a,b\}$ if and only if it is an *odd multi-cactus* (built by iteratively pasting odd cycles of parallel "green" bundles connected by single "red" edges). They leave the degenerate algebraic regimes $a=0$ (equivalently $\{0,1\}$) and $a+b=0$ (equivalently $\{-1,+1\}$) outside the $ab(a+b)\neq 0$ hypothesis.

This note contributes four exact, machine-checked results closing and mapping the degenerate-weight phase diagram of `arXiv:2611.41853v1`:

1. **Universal 2-Weight Impossibility of Odd Multi-Cacti & Odd-Bipartition Invariant:** The odd-multi-cactus obstruction does *not* require $ab(a+b)\neq 0$ — it holds for **every** pair of distinct weights $\{a,b\}\subset\mathbb{Z}$ (including $\{0,1\}$ and $\{-1,+1\}$), because green-bundle totals cancel identically in $s(u_i)-s(v_i)=r_{i-1}-r_i$, forcing $r_0\neq r_1\neq\cdots\neq r_{2m}\neq r_0$ around an odd cycle of $2m+1$ bundles. Moreover, pasting two bipartite graphs with $|A_i|=|B_i|\equiv 1\pmod 2$ along a green bundle preserves $|A|=|B|\equiv 1\pmod 2$, giving a clean necessary parity condition (and immediately explaining why every connected bipartite multigraph with an even-sized color class passes $\{0,1\}$ via a spanning-tree $T$-join).
2. **Complete $\{0,1\}$-Path Dichotomy ($a=0$ Regime):** For the simple path $P_n$ ($n\ge 2$), a proper $\{0,1\}$-edge-weighting exists **if and only if $n\not\equiv 2\pmod 4$**. For every $k\ge 1$, $P_{4k+2}$ admits *no* proper $\{0,1\}$-weighting (leaf endpoints force $e_1=e_{4k-1}=1$ while interior properness forces $e_{2j-1}\neq e_{2j+1}$ across $2k-1$ odd steps), whereas $P_n$ admits explicit period-4 proper $\{-1,+1\}$- and $\{1,2\}$-weightings for every $n\ge 3$. This gives an infinite family of simple trees in quadrant `(T, T, F)` separating $\{0,1\}$ from both $\{1,2\}$ and $\{-1,+1\}$.
3. **Universal $\{-1,+1\}$ Leaf-Pinning Gadget & Two Infinite Non-Odd-Multi-Cactus $\{-1,+1\}$-Obstruction Families ($a+b=0$ Regime):** Under weights $\{-1,+1\}$, a single pendant leaf on a degree-3 vertex forces its two non-leaf incident edges to carry equal weights (a perfect equality gadget), while two pendant leaves on a degree-3 vertex force both leaves to match the stem $e_0$ with total vertex sum $3e_0$. Chaining this gadget produces two infinite families of **simple bipartite graphs** that are **not** odd multi-cacti, pass both $\{1,2\}$ and $\{0,1\}$ constructively, yet admit **no** proper $\{-1,+1\}$-weighting:
   - **Simple trees $T_t$ ($t\ge 0$, $4t+6$ vertices):** spine $u_0,\dots,u_{2t+1}$, two leaves at $u_0$ and $u_{2t+1}$, one leaf at each interior $u_1,\dots,u_{2t}$ (starting at $T_0 = \mathrm{DoubleStar}(2,2)$ on 6 vertices).
   - **Leaf-pinned even cycles $C_{2k}^{\mathrm{pin}}$ ($k\ge 2$, $4k-2$ vertices):** even cycle $C_{2k}$ with one pendant leaf attached to $2k-2$ consecutive cycle vertices, leaving two adjacent degree-2 vertices. Notice $C_{2k}^{\mathrm{pin}}$ has $|A|=|B|=2k-1$ (both odd!) yet still admits an explicit proper $\{0,1\}$-weighting for all $k\ge 2$.
4. **Complete Four-Quadrant Phase Diagram:** Across the triple `(passes {1,2}, passes {-1,+1}, passes {0,1})`, all four structurally admissible quadrants `(T,T,T)`, `(T,T,F)`, `(T,F,T)`, and `(F,F,F)` are realized by explicit small simple bipartite graphs (`C_4`, `P_6`, `T_0 = DoubleStar(2,2)` / `C_4^{pin}`, and `C_6`).

**Honest Scope Note:** We do not claim a complete structural characterization of all $\{0,1\}$- or $\{-1,+1\}$-unweightable bipartite multigraphs (which remains an open classification problem extending `arXiv:2611.41853v1`). We prove universal impossibility for all odd multi-cacti across all $\{a,b\}$, complete the $\{0,1\}$ classification on paths, and prove universal impossibility for the two infinite $\{-1,+1\}$ obstruction families $T_t$ and $C_{2k}^{\mathrm{pin}}$ alongside explicit constructive witnesses for the remaining regimes.

---

## 2. Main Mathematical Results

### Theorem 1 (Universal 2-Weight Impossibility of Odd Multi-Cacti & Bipartition Parity)
Let $a,b\in\mathbb{Z}$ be any two weights (without assuming $ab(a+b)\neq 0$). On any odd cycle of $2m+1$ green bundles ($m\ge 0$) with arbitrary bundle totals $g_0,\dots,g_{2m}\in\mathbb{Z}$ and connecting red edges $r_0,\dots,r_{2m}\in\{a,b\}$ ($r_{2m+1}=r_0$), the properness inequalities
$$g_i + r_i \neq g_i + r_{i+1} \qquad (0\le i \le 2m)$$
are unsatisfiable. Furthermore, pasting two odd multi-cacti with $|A_1|=|B_1|\equiv 1\pmod 2$ and $|A_2|=|B_2|\equiv 1\pmod 2$ along a single green bundle yields $|A|=|A_1|+|A_2|-1 \equiv 1\pmod 2$ and $|B|=|B_1|+|B_2|-1 \equiv 1\pmod 2$.

### Theorem 2 (Exact $\{0,1\}$-Path Dichotomy & Constructive $\{-1,+1\}$ / $\{1,2\}$ Weightings)
For every integer $n\ge 2$:
- $P_n$ admits a proper $\{0,1\}$-edge-weighting if and only if $n\not\equiv 2\pmod 4$. Specifically, for all $k\ge 1$, $P_{4k+2}$ has no proper $\{0,1\}$-weighting, while for $n\not\equiv 2\pmod 4$ ($n\ge 3$), at least one bipartition class has even cardinality and its unique spanning-tree $T$-join yields a proper $\{0,1\}$-weighting.
- For every $n\ge 3$, the period-4 patterns $[1,1,-1,-1,\dots]$ and $[1,1,2,2,\dots]$ are proper $\{-1,+1\}$- and $\{1,2\}$-edge-weightings of $P_n$, respectively.

### Theorem 3 (Universal $\{-1,+1\}$ Leaf-Pinning Lemma & Infinite Obstruction Families $T_t$, $C_{2k}^{\mathrm{pin}}$)
Over $\{-1,+1\}$:
1. *(1-leaf equality gadget)* If $w_1,w_2,e_0\in\{-1,+1\}$ satisfy $w_1+w_2+e_0\neq w_1$, then $w_2=e_0$.
2. *(2-leaf endpoint pin)* If $w_1,w_2,e_0\in\{-1,+1\}$ satisfy $w_1+w_2+e_0\neq w_1$ and $w_1+w_2+e_0\neq w_2$, then $w_1=w_2=e_0$ and $w_1+w_2+e_0=3e_0$.
3. *(Infinite tree obstructions $T_t$, $t\ge 0$)* Every spine edge of $T_t$ is pinned to $x=e_0$, forcing spine vertex sums to alternate $s(u_{2j})=3x$, $s(u_{2j+1})=x$ for $0\le i\le 2t$, which collides with the right-endpoint pin $s(u_{2t+1})=3x=s(u_{2t})$. Hence $T_t$ has no proper $\{-1,+1\}$-weighting for any $t\ge 0$, while admitting explicit proper $\{0,1\}$- and $\{1,2\}$-weightings for all $t\ge 0$.
4. *(Infinite unicyclic obstructions $C_{2k}^{\mathrm{pin}}$, $k\ge 2$)* Leaf-pinning along vertices $0,\dots,2k-3$ forces $e_{2k-1}=e_0=e_1=\cdots=e_{2k-3}$, making the two adjacent degree-2 vertices satisfy $s(2k-2)=e_{2k-3}+e_{2k-2}=e_{2k-2}+e_{2k-1}=s(2k-1)$. Hence $C_{2k}^{\mathrm{pin}}$ has no proper $\{-1,+1\}$-weighting for any $k\ge 2$, while admitting explicit proper $\{0,1\}$- and $\{1,2\}$-weightings for all $k\ge 2$.

---

## 3. Machine Verification & Reproducibility

### Exact Zero-Float Python Verifier
- Script: `src/verify_bipartite_edge_weighting_phase_diagram.py`
- Run: `python -W error src/verify_bipartite_edge_weighting_phase_diagram.py`
- AST audit: `0/0/0` (zero float literals, zero `float()` calls, zero `ast.Div` operators).
- Verified checks:
  - **Part 1:** Exhaustive verification across 7 odd multi-cacti (`K_2`, `K_2^2`, `K_2^3`, `C_6`, multigraph `C_6`, `C_10`, pasted `C_6 + C_6`) failing `{1,2}`, `{-1,1}`, `{0,1}`, and `{2,5}`.
  - **Part 2:** Exhaustive `{0,1}` dichotomy on $P_n$ ($n=2\dots 14$) + constructive $\{0,1\}$, $\{-1,+1\}$, and $\{1,2\}$ weightings up to $n=100$.
  - **Part 3:** Exhaustive $\{-1,+1\}$ impossibility and $\{0,1\}/\{1,2\}$ feasibility on $T_0,T_1,T_2$ and $C_4^{\mathrm{pin}},C_6^{\mathrm{pin}},C_8^{\mathrm{pin}}$, plus explicit constructive $\{0,1\}$ and $\{1,2\}$ weightings on $T_t$ ($t=0\dots 20$) and $C_{2k}^{\mathrm{pin}}$ ($k=2\dots 20$).
  - **Part 4:** Exhaustive 4-quadrant phase diagram realization across 10 benchmark graphs + spanning-tree $T$-join $\{0,1\}$-weightings on 4 even-class bipartite multigraphs.
- Digest: `SHA256-16: 526c4fd009c55bdd` (`OVERALL: ALL PASS`, `0.45s`).

### Zero-Dependency Lean 4.36.0 Kernel
- File: `lean/BipartiteEdgeWeightingPhaseDiagram.lean`
- Run: `lean -DwarningAsError=true lean/BipartiteEdgeWeightingPhaseDiagram.lean`
- Headline theorems (all `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  1. `odd_multi_cactus_universal_two_weight_impossibility` (`[propext, Quot.sound]`) + `odd_multi_cactus_pasting_odd_invariant`
  2. `path_zero_one_exact_impossibility_4k2` (`[propext, Quot.sound]`) + `pathPM1_proper_all_n`
  3. `tree_Tt_pm1_impossibility` (`[propext, Quot.sound]`)
  4. `pinned_cycle_pm1_impossibility` (`[propext, Quot.sound]`)
  5. `four_quadrant_ab_phase_diagram_cert` (`[propext]`-only)
