# Sweep #4307 — Singular Value Decomposition for Visual Geometry Model Compression: Constructive Lean 4 Universal SVD square-layer compression proving whenever truncated rank satisfies `2 * r < d` for `1 <= d`, factorized storage `r * (d + d)` strictly reduces weights relative to dense `d * d` (`r * (d + d) < d * d`) (`arXiv:2612.00946`)

- **Date (UTC):** 2026-12-04T12:05:30Z
- **Original author(s):** Yusen Peng, Haoxuan Wang, Jiachen Tao, Yasutomo Kawanishi, Yan Yan ([arXiv:2612.00946](https://arxiv.org/abs/2612.00946))
- **Contribution:** `contributions/2026-12-04_svd-visgeom-rank-lean` (#4204)
- **Verification:** Python `0/0/0` (`6f63b9550c39271c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SVD square-layer compression proving whenever truncated rank satisfies `2 * r < d` for `1 <= d`, factorized storage `r * (d + d)` strictly reduces weights relative to dense `d * d` (`r * (d + d) < d * d`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SVD Visual-Geometry Model Low-Rank Compression Dominance) (`0/0/0`):** exact arithmetic audit (`6f63b9550c39271c`).
