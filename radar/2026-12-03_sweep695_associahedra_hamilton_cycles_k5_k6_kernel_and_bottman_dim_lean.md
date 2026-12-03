# Sweep #695 — Hamilton Cycles on 2-Associahedra via Phase-Switching Edges: Lean 4 Kernel-Verified Explicit Flip Cycles on K_5 & K_6, Catalan Regularity & Bottman 2-Associahedron Dimension (`arXiv:2612.03998`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Spencer Backman, Hung P. Hoang & Daria Poliakova ([arXiv:2612.03998](https://arxiv.org/abs/2612.03998))
- **Contribution:** `contributions/2026-12-03_associahedra-hamilton-cycles-k5-k6-kernel-and-bottman-dim-lean` (#677)
- **Verification:** Python `0/0/0` (`b1782b27acd5f117`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Kernel-Verified `K_5` (5-cycle) & `K_6` (14-cycle) Flip Cycles & Bottman Dimension (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** verifies every single diagonal flip in `K_5, K_6`, Catalan regularity, and `dim(W_{[n]}) = n - 2`.
  - **Explicit `K_5, K_6, K_7` (42-vertex) Triangulation-Flip Hamiltonian Audit (`0/0/0`):** constructs and checks explicit spanning flip cycles on `K_5, K_6, K_7` and 25 Catalan edge-integrality cases.
