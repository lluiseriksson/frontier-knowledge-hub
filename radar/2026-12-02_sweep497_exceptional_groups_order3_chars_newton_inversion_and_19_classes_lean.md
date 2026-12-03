# Sweep #497 — Characters of Exceptional Groups at Order-3 Elements: Constructive Newton Inversion, Zero-Axiom 19-Class Cert (G_2–E_8) & First-Principles 5-Group Root Audit in Lean 4 (`arXiv:2612.01148`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Chayan Karmakar ([arXiv:2612.01148](https://arxiv.org/abs/2612.01148))
- **Contribution:** `contributions/2026-12-02_exceptional-groups-order3-chars-newton-inversion-and-19-classes-lean` (#480)
- **Verification:** Python `0/0/0` (`386847259335467f`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Newton Inversion & Zero-Axiom 19-Class Exceptional Order-3 Cert (Lean 4 `3/3`, `0 Classical.choice`, `1` axiom-free):** proves `chi_adj = rk + 3|Phi_t^+| - |Phi^+|`, proves `sum C(n,k) Delta^k g(x) = g(x+n)` (`lem:newton`), and certifies ALL `19/19` classes across `G_2, F_4, E_6, E_7, E_8` with `[]` axioms.
  - **First-Principles 5-Group Cartan BFS & Multivariate `Z_{(3)}` Newton Audit (`0/0/0`):** builds `G_2, F_4, E_6, E_7, E_8` from scratch (`6, 24, 36, 63, 120` pos roots), confirms `19/19` Table 2 classes, and verifies degree-4 2-var Newton reconstruction on `121` `Z^2` lattice points.
