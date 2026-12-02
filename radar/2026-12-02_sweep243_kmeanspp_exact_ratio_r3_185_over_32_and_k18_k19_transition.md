# Sweep #243 — The Exact Approximation Ratio of $k$-means++ (`arXiv:2611.14573v3`)

- **Date (UTC):** 2026-12-02T06:18:50Z
- **Original author:** Aravind Reddy ([arXiv:2611.14573](https://arxiv.org/abs/2611.14573))
- **Contribution:** `contributions/2026-12-02_kmeanspp-exact-ratio-calculus-free-r3-185-over-32-and-k18-k19-phase-transition` (#222)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 83bc5876f4f413d2`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Calculus-free algebraic optimality proof of $R_3 = 185/32$ at $p^*_1 = 11/5$ via $(5p - 11)^2 / (32(1+p)^2) \ge 0$.
  - Exact hub recurrence vs closed-form equivalence ($m = 0 \dots 18$) and universal binomial absorption identity driving the finite-$N$ reservoir formula.
  - Independent exact rational certification of the $k = 18 \leftrightarrow 19$ phase transition ($J_{18} > 2 + 2H_{17}$, $J_{19} < 18358381/2042040 = 2 + 2H_{18}$), rank 1–4 margins $[0, 21/2, 74/3, 455/12]$, and universal SOS positivity.
