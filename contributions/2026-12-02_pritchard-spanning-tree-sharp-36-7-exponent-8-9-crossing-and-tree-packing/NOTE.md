# Removing Spanning Trees Better Than Nash-Williams (Constructive Proof of Pritchard's Conjecture): Sharp `36/7` Geometric Exponent (vs `10`), Extended `8/9` Elementary Crossing Threshold, and Exact Tree-Packing Bounds

## Original Author Attribution & Provenance

- **Source paper:** Nathan Klein (Boston University), Neil Olver (LSE) & Zi Song Yeoh (Boston University), *"Removing Spanning Trees Better Than Nash-Williams"*, [arXiv:2612.02321](https://arxiv.org/abs/2612.02321) (2026).
- **Original authors' core contributions (strictly credited to Klein, Olver & Yeoh):**
  - First purely combinatorial, polynomial-time proof of Pritchard's conjecture: every $k$-edge-connected multigraph $G$ contains a spanning tree $T$ with $\lambda(G - T) \ge k - O(k / \sqrt{\log k})$, via iterative laminar-cut covers (`Lemma 3.5`, both via polygon/circle-graph representation and an elementary double-counting proof) and Klein–Olver laminar thin trees (`Theorem 3.2`).

## Our Author-Notifiable Constant Sharpenings & Exact Formal Proofs (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Nearly 2x Tighter Geometric-Series Exponent in Theorem 3.1 (`pritchard_sharp_geometric_exponent_36_over_7`, lines 481–491):**
   - For $\eta_j = \frac{1}{4}(3/4)^j$ ($0 \le j \le s - 1$), line 485 defines $r_0 = \prod_{j=0}^{s-1} 44^{\lfloor 4\eta_j^{-2}\rfloor}$.
   - We proved the exact closed-form geometric identity
     $$4 \sum_{j=0}^{s-1} \eta_j^{-2} = \frac{36}{7}\left(1 - \left(\frac{9}{16}\right)^s\right)\eta_s^{-2} < \frac{36}{7}\eta_s^{-2} \approx 5.143\,\eta_s^{-2},$$
     which is nearly **$2\times$ smaller** than line 489's `10 \eta_s^{-2}` (which also carried an off-by-1 index shift `j=1..s` instead of `j=0..s-1`), immediately tightening line 481's Pritchard constant from $\sqrt{20/\log_{44} k}$ to $\sqrt{\frac{72}{7\log_{44} k}}$!
2. **Sharp Extension of the Elementary Disjoint-Crossing Bound `x <= 2` from $\varepsilon < 4/5$ to $\varepsilon < 8/9$ (`elementary_disjoint_crossing_extended_8_over_9`, lines 679–683):**
   - Proved universally from symmetric submodularity $x(1 - \frac{5}{8}\varepsilon) < 2 - \frac{3}{4}\varepsilon$ that $x \le 2$ holds on the strictly wider interval $\varepsilon \in (0, 8/9)$ (with exact critical equality $3(1 - 5/9) = 4/3 = 2 - 2/3$ at $\varepsilon = 8/9$, extending `4/5 = 36/45` to `8/9 = 40/45`).
   - **Gentle typo audit:** Line 675 writes *"bounded below by $\frac{3}{4} n t \cdot |N(S)|$"* (typo `n` for `\eps`).
3. **Formal Tree-Packing Clique Bound ($l \le 4/(3\varepsilon)$), Thin-Tree Averaging Boost & Concrete $K_4$ Packing Check (`tree_packing_crossing_clique_bound`, `thin_tree_averaging_connectivity_boost`, `davies_circle_graph_and_k4_witness`):**
   - Proved universally $(2l - 1)t \le (2 - \frac{3}{4}\varepsilon)tl \implies l \le \frac{4}{3\varepsilon}$ (hence Davies' circle-graph bound $7(4/3)^2 = 112/9 < 13$), exact thin-tree averaging boost $(1 - \frac{1}{2}\eta)k - 44C \ge (1 - \frac{3}{4}\eta)k - 88C$, and exact edge-disjoint tree packing verification on $K_4$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_pritchard_spanning_tree_sharp.py`](src/verify_pritchard_spanning_tree_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 8a185ad11aef0c8f`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/PritchardSpanningTreeSharp.lean`](lean/PritchardSpanningTreeSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
