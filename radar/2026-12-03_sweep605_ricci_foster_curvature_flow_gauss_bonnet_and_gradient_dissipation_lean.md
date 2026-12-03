# Sweep #605 — Prescribed Ricci-Foster Curvature Flow on Graphs: Constructive Lean 4 Topological Gauss-Bonnet Sum Rule (= 1), Exact C_n / K_n Curvatures & Convex Gradient Flow Dissipation (`arXiv:2612.01850`)

- **Date (UTC):** 2026-12-03T03:40:21Z
- **Original author(s):** Wenhuang Chen & Bobo Hua ([arXiv:2612.01850](https://arxiv.org/abs/2612.01850))
- **Contribution:** `contributions/2026-12-03_ricci-foster-curvature-flow-gauss-bonnet-and-gradient-dissipation-lean` (#589)
- **Verification:** Python `0/0/0` (`5c76a23c0a0259f4`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Ricci-Foster Gauss-Bonnet Sum Rule (`= 1`), `C_n`/`K_n` & Gradient Dissipation (Lean 4 `4/4`, `0 Classical.choice`):** proves `sum kappa_RF(e) = 1` from Foster's First Theorem, exact `1/n` on `C_n` and `2/(n(n-1))` on `K_n`, and quadratic gradient-flow energy drop.
  - **16-Graph Exact Rational Grounded-Laplacian Audit (`0/0/0`):** verifies exact effective resistances, Foster's Theorem, and `sum kappa_RF == 1` on trees, cycles, cliques, and non-uniform weighted graphs.
