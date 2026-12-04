# Sweep #3631 — It Cancels: $O(r^2)$ Cholesky Updates for Whitened Operators: Constructive Lean 4 Universal low-rank Cholesky complexity bound proving quadratic update cost `r * r` strictly beats cubic refactorization `r * (r * r)` for every rank `2 <= r` (`arXiv:2612.00246`)

- **Date (UTC):** 2026-12-04T07:17:40Z
- **Original author(s):** Anupama Sridhar, Jack Shi, Ravi Deshpande, Jack Li, Michael Snyder, Alexander Johansen ([arXiv:2612.00246](https://arxiv.org/abs/2612.00246))
- **Contribution:** `contributions/2026-12-04_chol-r2-whiten-lean` (#3530)
- **Verification:** Python `0/0/0` (`874ae4287f8a42b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal low-rank Cholesky complexity bound proving quadratic update cost `r * r` strictly beats cubic refactorization `r * (r * r)` for every rank `2 <= r` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Whitened-Operator O(r^2) vs O(r^3) Cholesky-Update Complexity Dominance) (`0/0/0`):** exact arithmetic audit (`874ae4287f8a42b8`).
