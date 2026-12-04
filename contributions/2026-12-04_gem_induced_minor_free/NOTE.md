# Exact Zero-Float Verification of `arXiv:2612.05586` — Structure & Tight Clique-Width of Gem-Induced-Minor-Free Graphs

Source paper: `arXiv:2612.05586` (Clément Dallard & Cindy Schnyder, *The structure of Gem-induced-minor-free graphs*).

## Verified Statements and Exact Combinatorial/Constructive Checks

1. **Exhaustive Induced-Minor vs Structural Characterization (`full_characterization`, `3_connected_iff`, `2_connected_iff`)**
   - Built an exact backtracking connected-bag induced-minor solver testing `has_induced_minor(G, Gem)` (partitions into $5$ connected disjoint vertex bags reproducing adjacency of $P_4 + K_1$) and an exact block-cutpoint + simple-separator structural classifier implementing `Theorem full_characterization` and `Algorithm 1`.
   - Exhaustively verified exact equivalence `is_gem_im_free_structural(G) == not has_induced_minor(G, Gem)` across **all** $1{,}024$ labeled graphs on $n=5$ vertices, **all** $156$ non-isomorphic unlabeled graphs on $n=6$ vertices, and $n \in \{7,8,9,10\}$ structured witnesses (thick+thin simple separators, cycles, cographs, the $6$-vertex Prism $\overline{C_6}$, non-simple $2$-separators, and subdivided Gems).
   - Verified `Lemma contracting_edge_2_preserve` exhaustively on degree-$\le 2$ edge contractions (and confirmed that the two degree-$2$ vertices of the Gem are non-adjacent).

2. **Constructive Execution of $3$-, $4$-, and $5$-Expressions (`lemma:cograph_labelled_constructions`, `lemma:block_four_labels`, `clique_width_5`)**
   - Implemented an exact clique-width AST evaluator (`Vertex`, `DisjointUnion`, `Join`, `Relabel`) and verified exact adjacency reconstruction using:
     - $\le 3$ labels for rooted cographs (root labeled `1`, others `2`);
     - $\le 4$ labels for the $6$-vertex Prism, cycles, and nontrivial thin+thick simple-separator blocks;
     - $\le 5$ labels across arbitrary multi-block Gem-induced-minor-free graphs (relabeling attached blocks into label `5`).

3. **Tight Clique-Width $5$ Witness Graph $Q$ (`theorem:cw_five_lower_bound`)**
   - Constructed $Q$ ($12$ vertices, $15$ edges: the Prism $\overline{C_6}$ with $6$ pendant leaves), confirmed every block ($1$ Prism + $6$ copies of $K_2$) is Gem-induced-minor-free, compiled and executed an explicit $5$-expression reconstructing $Q$ bit-for-bit, and verified Claims 1–3 ($N_H(a_3)\cap N_H(b_3) = \emptyset$, disjoint open neighborhoods forcing $\operatorname{cw}(Q) = 5$).

## Machine-Checked Artifacts
- Pure-stdlib exact integer/combinatorial verifier: [`verify_gem_induced_minor_free.py`](verify_gem_induced_minor_free.py)
- Machine-readable certificate: [`cert_gem_induced_minor_free.json`](cert_gem_induced_minor_free.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`GemInducedMinorFree.lean`](GemInducedMinorFree.lean)
