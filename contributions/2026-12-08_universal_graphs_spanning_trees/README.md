# Universal Graphs for Spanning Trees (`arXiv:2612.11535`)

Pure-stdlib exact graph separator/expansion verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of spanning-tree universal graphs `s(n) = (1 + o(1)) n ln n` (arXiv:2612.11535):

- Constructive verification of Lemma `lem:separator` across paths, binary/ternary trees, and caterpillars: every component of `T - S` has size `<= h`, 1–2 attachments in `S`, and at most `k - 1` components have 2 attachments.
- Bipartite expansion thresholds (`4a` vs `s - (s-a)/4`) and universal edge savings `n * H_n < C(n, 2)`.

## Files
- `verify_universal_graphs_spanning_trees.py` — pure-stdlib exact greedy tree separator verifier.
- `lean/UniversalGraphsSpanningTrees.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
