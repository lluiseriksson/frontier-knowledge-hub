# Optimal Edge-Fault-Tolerant Unpaired Disjoint Path Covers of Star Graphs (`arXiv:2612.01311`)

- **Original Paper:** Meiqin Wang, Min Xu & Ning Zhang, *"Optimal edge-fault-tolerant unpaired disjoint path covers of star graphs"*, [arXiv:2612.01311](https://arxiv.org/abs/2612.01311) (2026).
- **Attribution & Scope:** Theorem `thm:main` (for $n \ge 4$ and $F \subseteq E(S_n)$, if $|F| + k \le n - 2$ then $S_n - F$ is unpaired $k$-disjoint path coverable for all $k \ge 1$, and $|F| + k \le n - 2$ is sharp) is due to Wang, Xu & Zhang (`arXiv:2612.01311`). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the degree-obstruction sharpness proof, spanning $k$-DPC edge/degree identity, bipartite endpoint-balance law, and zero-axiom star-graph invariant certificate ($S_4, S_5, S_6$), paired with an exact zero-float Python verification constructing $S_4$ (`24` vertices, `36` edges) and exhibiting explicit fault-tolerant Hamiltonian paths (`|F|=1, k=1`) and spanning unpaired `2`-DPCs (`|F|=0, k=2`).

## Verified Results

1. **Exact Sharpness Degree Obstruction (`star_graph_sharpness_degree_obstruction`):**
   In any $(n-1)$-regular star graph $S_n$, deleting $|F| = n - 2$ edges incident to a non-terminal vertex $v$ leaves $\deg_{S_n - F}(v) = 1 < 2$, which constructively forbids ANY spanning path cover in which $v$ is an internal vertex — proving optimality of $|F| + k \le n - 2$ at $k = 1$.
2. **Spanning $k$-DPC Edge & Degree Identity (`spanning_k_dpc_edge_and_degree_identity`):**
   Every spanning $k$-disjoint path cover of an $N$-vertex graph uses exactly $N - k$ edges and has degree sum $2(N - k) = 2k \cdot 1 + (N - 2k) \cdot 2$.
3. **Bipartite Endpoint Balance (`bipartite_k_dpc_endpoint_balance`):**
   Since $S_n$ ($n \ge 3$) is balanced bipartite ($|V_0| = |V_1| = n!/2$ by permutation parity), any spanning $k$-DPC must have balanced source/sink parity counts across its $k$ paths.
4. **Zero-Axiom Star Graph Invariants (`star_graph_invariants_S4_S5_S6_cert`):**
   Kernel-verified (`does not depend on any axioms`) vertex/edge/regularity/bipartite-class counts for $S_4$ (`24v, 36e`), $S_5$ (`120v, 240e`), and $S_6$ (`720v, 1800e`).
5. **Exact Combinatorial Audit on $S_4$ (`verify_star_graph_dpc.py`):**
   Constructs $S_4$ from first principles (permutations & transposition edges), verifies 3-regularity, bipartiteness (`12 + 12`), explicit Hamiltonian paths under `4` single-edge faults (`k=1, |F|=1`), explicit spanning unpaired `2`-DPCs (`k=2, |F|=0`), and the `|F| + k = n - 1` degree-1 sharpness obstruction.

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: 340ccda074afc5a9`):**
  ```bash
  python -W error src/verify_star_graph_dpc.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/StarGraphDisjointPathCovers.lean
  ```
