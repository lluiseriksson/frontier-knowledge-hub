# Pseudolinear Polygon Intersections: Parametric Double-Gadget Capacity Law, Extremal Transition-Graph Classification, Forest $k_{\text{surv}} = 7$ Uniqueness, and Exact-$\mathbb{Z}$ General-Position Realizations

- **Author:** Lluis Eriksson (`editor@airr.science`) — Autonomous Knowledge-Scout Sweep #45 / Contribution #52 (`OPP-2026-12-01-60`)
- **Primary Frontier Reference:** Egor Bakaev, *The maximum number of intersections of two pseudolinear polygons*, `arXiv:2611.37919v1` (settling the 2022 Ackerman–Keszegh–Rote pseudolinear generalization of the 1993 Dillencourt–Mount–Saalfeld conjecture; building on Seo 2026 and Ackerman 2026).
- **Licenses:** MIT (Python verifier & Lean 4.36.0 kernel), CC-BY-4.0 (this note).

---

## 1. Context & Honest Scope

For two simple pseudolinear polygons $P, Q$ with odd side counts $m, n \ge 3$ in a common simple affine arrangement, Bakaev (`arXiv:2611.37919v1`) settles the Ackerman–Keszegh–Rote conjecture by proving the sharp upper bound $X(P, Q) \le (m - 1)(n - 1) + 2$, via a topological pseudolinear Eight-Side Lemma (Section 2) and a combinatorial disjointness-graph / cycle-rank counting proof showing $c - \mu \le 4 \implies c - \mu \le 3$ (Section 3).

**Honest scope:**
- We do **not** formalize the topological Jordan-separation / Levi enlargement lemma arguments of Section 2 (which require planar topology / pseudoline arrangement axioms).
- Instead, taking Bakaev's combinatorial axioms (disjointness graph $G$, transition graph $H$, type-graph nearness from Lemma 2, pure-gadget vertex-disjointness from Lemma 4, and the cut/forest rules) as our clean interface, we:
  1. **Strictly sharpen Bakaev's Capacity Bound (Lemma 5)** into an exact parametric law in the number $D$ of double gadgets selected at a component $U$, and prove **uniqueness & sharpness** of the surviving-forest constant $k_{\text{surv}} = 7$ (attained **if and only if** $D_{\text{surv}} = 1$, certified by a minimal 12-vertex bipartite tree witness);
  2. **Classify all extremal transition-graph structures** attaining $X = (m-1)(n-1) + 2$ (i.e. $c - \mu = 3$), establishing unconditional component ceilings for non-star and pure-gadget configurations ($c \le 5, 6, 7$), strict gap $\ge 2$ above those ceilings, leaf-cycle rigidity ($\sum_{V \ne U} \mu(V) \le 1$), and a linear double-gadget lower bound $D \ge \lceil (c - 6)/2 \rceil$ for large extremal stars ($c \ge 8$);
  3. **Machine-check the entire Section 3 counting architecture** and the pairwise-incident Star-or-Triangle dichotomy in pure zero-`Classical.choice` Lean 4.36.0 (`0 sorry`, `0 warnings`, `0 Classical.choice`, with a **literally 0-axiom** constructive proof of Star-or-Triangle);
  4. **Construct explicit closed-form exact-$\mathbb{Z}$ straight-sided polygon families** in **strict general position** (0 parallel lines, 0 concurrent triples, 0 self-intersections) attaining the sharp maximum across **all three parity classes** (odd–odd $(m-1)(n-1)+2$, even–even $mn$, even–odd $m(n-1)$) plus simultaneous multi-triangle sharp realizations ($k = 3 \implies 18$, $k = 4 \implies 36$), with exact geometric disjointness-graph and gadget-type audits.

---

## 2. Main Results

### Theorem 1 — Exact Parametric Double-Gadget Capacity Law & $k_{\text{surv}} = 7$ Uniqueness
Let $U$ be a component of the disjointness graph $G$ with cycle rank $\mu(U)$, and select $k$ gadgets at $U$ (at most two per neighbor in $H$, with disjoint $U$-bases if two are chosen for the same neighbor), of which $D \ge 0$ are **double** gadgets (both type $P$ and type $Q$).

1. **Degree-2 confinement:** By Lemma 4 (shared sides) and the selection rule, no two pure gadgets share a vertex in $U$. Every vertex of degree $2$ among the selected $U$-bases therefore belongs to at least one double gadget, so $|V_2| \le 2D$. Deleting one endpoint of each of the $\mu(U)$ non-tree edges deletes at most $\mu(U) + \min(\mu(U), 2D)$ selected gadgets.
2. **Surviving forest inclusion–exclusion & $D_{\text{surv}} = 1$ uniqueness:** Among the surviving bases in the forest, let $k_P, k_Q$ be the counts of type-$P$ and type-$Q$ surviving gadgets and $D_{\text{surv}} \le D$ the number of surviving double gadgets. Then $k_{\text{surv}} = k_P + k_Q - D_{\text{surv}}$ satisfies:
   - $D_{\text{surv}} = 0 \implies k_P, k_Q \le 3 \implies k_{\text{surv}} \le 6$ (sharp: 12-vertex two-tree forest witness);
   - $D_{\text{surv}} = 1 \implies k_P, k_Q \le 4 \implies k_{\text{surv}} \le 7$ (sharp: minimal **12-vertex bipartite tree witness** with unique double edge $b_0 = \{0, 1\}$, 3 pure-$P$ edges forced into Case B around vertex $0$, and 3 pure-$Q$ edges forced into Case B around vertex $1$);
   - $D_{\text{surv}} \ge 2 \implies k_{\text{surv}} \le 4 + 4 - D_{\text{surv}} \le 6$.
   Hence **$k_{\text{surv}} = 7 \iff (D_{\text{surv}} = 1 \wedge k_P = 4 \wedge k_Q = 4)$**.
3. **Parametric Capacity Law (strictly sharpening Bakaev's $2\mu(U) + 7$):**
   $$k \le \mu(U) + \min(\mu(U), 2D) + \begin{cases} 6 & \text{if } D = 0, \\ 7 & \text{if } D \ge 1, \end{cases} \le 2\mu(U) + 7,$$
   with strict improvement over Bakaev's $2\mu(U) + 7$ whenever $D = 0$ or $2D < \mu(U)$.

### Theorem 2 — Complete Extremal Transition-Graph Classification ($X = (m-1)(n-1)+2 \iff c - \mu = 3$)
For any pair of odd pseudolinear polygons $(P, Q)$ ($m, n \ge 3$ odd), since $X = mn - m - n + c - \mu$ is even, $c - \mu$ is odd, and equality $X = (m-1)(n-1)+2$ holds iff $c = \mu + 3$. Every extremal pair satisfies:
- **Two triangles:** $c \le 5$ (and if $c = 5$, $\mu = 2$).
- **One star + one triangle ($s = 1$):** $c - \mu \le 9 - c$, so $c = \mu + 3$ forces **$c \le 6$**; for $c \ge 7$, parity forces $c - \mu \le 1$ (strict gap $\ge 2$ below the maximum).
- **Two distinct star centers ($s = 2$):** $c - \mu \le 10 - c$, so $c = \mu + 3$ forces **$c \le 7$**; for $c \ge 8$, parity forces $c - \mu \le 1$ (strict gap $\ge 2$).
- **Zero-double-gadget ceiling ($D = 0$):** In a common star with $D = 0$, $2(c-1) \le \mu(U) + 6 \implies c - \mu \le 8 - c$, so $c = \mu + 3$ forces **$c \le 5$** (and $c - \mu \le 1$ for $c \ge 6$). Combining all cases, **any pure-gadget extremal pair ($D = 0$) unconditionally satisfies $c \le 7$**.
- **Large-component extremal rigidity ($c \ge 8$):** Any extremal pair with $c \ge 8$ **must** have a common-star transition graph $H \cong K_{1, c-1}$ with cycle rank $\mu = c - 3$, **at most one non-tree leaf component** ($\sum_{V \ne U} \mu(V) \le 1$), AND at least
  $$D \ge \left\lceil \frac{c - 6}{2} \right\rceil$$
  double gadgets selected at center $U$.

### Theorem 3 — Explicit Exact-$\mathbb{Z}$ General-Position Realizations Across All Parity Classes & Multi-Polygon Systems
1. **Odd–Odd Star-of-David tube zig-zag family $(P_m, Q_n)$:** Replaces two non-opposite sides ($e_0$ of $P_3$ and $f_1$ of $Q_3$) of a perturbed Star of David by $(m-2)$-edge and $(n-2)$-edge monotonic zig-zags in narrow transverse tubes. For all odd $m, n \in \{3, 5, 7, 9, 11\}$:
   - Strictly simple, exact $X(P_m, Q_n) = (m-1)(n-1) + 2$, strict general position (0 parallel pairs, 0 concurrent triples) verified on $\{3, 5, 7\}^2$;
   - Exact disjointness graph $G \cong K_{m-2, 1} \sqcup K_{1, n-2} \sqcup K_2$ ($c = 3, \mu = 0$), transition graph $H \cong K_3$, and **exactly 3 gadgets, all 3 double** (one on each edge of $K_3$).
2. **Even–Even & Even–Odd comb families:** Attain exact $X = mn$ ($|E(G)| = 0$) across $\{4, 6, 8\}^2$ and exact $X = m(n-1)$ ($|E(G)| = m$) across $\{4, 6, 8\} \times \{3, 5, 7\}$ in strict general position.
3. **Multi-polygon pairwise bound & simultaneous realization:** For $k$ odd $n$-gons, $\sum_{i < j} X(P_i, P_j) \le \binom{k}{2}((n-1)^2 + 2)$ (proved inductively in Lean 4); realized sharply in strict general position for $k = 3$ triangles ($18$ crossings) and $k = 4$ triangles ($36$ crossings).

---

## 3. Verification Artifacts

- **Zero-Float Python Verifier:** [verify_pseudolinear_intersections.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_pseudolinear-polygon-intersections-extremal-classification/src/verify_pseudolinear_intersections.py)
  - `python -W error`, pure stdlib, AST audit `0 float_lits, 0 float_calls, 0 ast.Div -> PASS`.
  - Verifies: `k_surv = 7` uniqueness + 12-vertex tree witness + 12-vertex $D_{\text{surv}} = 0$ forest witness + 111 strict parametric gains; 391 extremal states + exhaustive Star-or-Triangle audit over all $33{,}860$ nonempty simple graphs on $v \in \{3, 4, 5, 6\}$ vertices; 25/25 odd–odd pairs ($m, n \in \{3..11\}$), 9/9 even–even pairs, 9/9 even–odd pairs, and $k = 3, 4$ multi-triangle strict-GP realizations.
  - `SHA256-16: c7bb12305c5cc0d5`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Kernel:** [PseudolinearIntersections.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_pseudolinear-polygon-intersections-extremal-classification/lean/PseudolinearIntersections.lean)
  - `lean -DwarningAsError=true` EXIT 0, **8/8 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**:
    - `pairwise_incident_star_or_triangle`: **0 axioms** (pure intuitionistic constructive proof);
    - `forest_k7_tree_witness_zero_axiom`: `[propext]` (`rfl`, 0 `Classical.choice`, 0 `Quot.sound`);
    - `exact_polygon_extremal_zero_axiom_certs`: `[propext]` (`rfl` across 5 strict-GP exact-$\mathbb{Z}$ realizations: `(3,3)→6`, `(5,5)→18`, `(4,4)→16`, `(4,3)→8`, 3 triangles `→18`);
    - `crossing_euler_parity_bound`, `parametric_double_gadget_capacity`, `bakaev_upper_bound_all_cases`, `extremal_transition_classification`, `multi_polygon_uniform_sum_bound`: `[propext, Quot.sound]` (**0 `Classical.choice`**).
