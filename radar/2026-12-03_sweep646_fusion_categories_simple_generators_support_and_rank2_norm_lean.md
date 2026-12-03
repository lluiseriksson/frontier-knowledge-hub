# Sweep #646 — Simple Generators of Fusion Categories in Arbitrary Characteristic: Constructive Lean 4 Support-Threshold Separation, Universal Rank-2 Grothendieck Norm Multiplicativity & Cassini Law (`arXiv:2612.02911`)

- **Date (UTC):** 2026-12-03T04:38:57Z
- **Original author(s):** Shlomo Gelaki ([arXiv:2612.02911](https://arxiv.org/abs/2612.02911))
- **Contribution:** `contributions/2026-12-03_fusion-categories-simple-generators-support-and-rank2-norm-lean` (#630)
- **Verification:** Python `0/0/0` (`6f1d373ba182b439`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Support-Threshold Separation & Universal Rank-2 Grothendieck Norm/Cassini Laws (Lean 4 `3/3`, `0 Classical.choice`):** proves `(2r - 2) - (r - 2) = r`, universal `N(u*v) = N(u)*N(v)` in `Z[X]/(X^2 - n*X - 1)`, and `N(X^k) = (-1)^k` for all `k, n`.
  - **477-Case Fusion Support & Rank-2 Obstruction Audit (`0/0/0`):** audits Boolean adjacency powers through `r = 8`, 384 norm products, 78 tensor powers, and 8 `p == 3 mod 4` Euler obstructions.
