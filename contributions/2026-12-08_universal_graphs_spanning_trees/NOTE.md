# Universal Graphs for Spanning Trees (`arXiv:2612.11535`)

- **Cycle:** `#1787` | **Contrib:** `#18298` | **Sweep:** `#19794`
- **Opportunity ID:** `OPP-2026-12-08-19824`
- **Domain:** `Extremal & Probabilistic Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_universal_graphs_spanning_trees.py`](./verify_universal_graphs_spanning_trees.py) — `CHECKS=260`, `OVERALL: ALL PASS`, `CERT_SHA256=1a3f04043ff863f03614cb6e4c6a0a9d6d17747a3bf0b3c554feb4b3c88bd58a`
- **Lean 4.36.0 Module:** [`lean/UniversalGraphsSpanningTrees.lean`](./lean/UniversalGraphsSpanningTrees.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves an n-vertex graph with n ln n + O(n ln ln n) edges contains every n-vertex tree, resolving Becker-Panagiotou-Pasch Conjecture 2 with limit s(n)/(n ln n) = 1.

- Constructively verified Lemma lem:separator across paths, binary/ternary trees, and caterpillars (components <= h, <= 2 attachments, at most k-1 two-attachment parts) plus expander ratios
- Formalized 20 Init-only Lean 4.36.0 theorems for separator attachment counts, bipartite expansion 4a / 4s-(s-a), and edge-cut inequalities (ALL_ZERO_BAD)
