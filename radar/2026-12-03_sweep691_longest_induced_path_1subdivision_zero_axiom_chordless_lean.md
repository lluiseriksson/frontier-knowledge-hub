# Sweep #691 — Longest Induced Path Problem via 1-Subdivision Exact Identity LIP(S(G)) = 2*LP(G) + 1: Zero-Axiom [] Lean 4 Bipartiteness, Universal Chordlessness & 3-Case Upper Bound (`arXiv:2612.04002`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Samuel Kroger & Hamidreza Validi ([arXiv:2612.04002](https://arxiv.org/abs/2612.04002))
- **Contribution:** `contributions/2026-12-03_longest-induced-path-1subdivision-zero-axiom-chordless-lean` (#673)
- **Verification:** Python `0/0/0` (`8eb841bd546645ba`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Zero-Axiom `[]` 1-Subdivision Chordlessness & Exact Identity `LIP_verts(S(G)) = 2*LP_edges(G) + 1` (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves bipartiteness and universal chordlessness with zero axioms, plus 3-case stub upper bound.
  - **7-Graph Exact `LP(G)` vs `LIP(S(G))` Brute-Force Audit (`0/0/0`):** certifies `LIP(S(G)) == 2*LP(G) + 1` across `P_4, C_4, C_5, K_4, K_{2,3}, W_4, Prism_3`.
