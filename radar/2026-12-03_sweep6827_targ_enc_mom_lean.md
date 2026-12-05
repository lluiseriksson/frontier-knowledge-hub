# Sweep #6827 — When is simple target encoding optimal? Moment exactness for sparse categorical features, and the limits of estimating their information: Constructive Lean 4 Universal One-Hot vs Target-Encoding Compression proving collapsing a `k`-level sparse categorical feature (`1 < k`) to 1 scalar target-encoded coordinate eliminates `k - 1` dummy columns with `1 ≤ k - 1`, `k - 1 < k`, and `(k - 1) + 1 = k`. (`arXiv:2611.37578`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Damián G. Hernández ([arXiv:2611.37578](https://arxiv.org/abs/2611.37578))
- **Contribution:** `contributions/2026-12-04_targ-enc-mom-lean` (#6566)
- **Verification:** Python `0/0/0` (`d2a9e8f0c45a699b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal One-Hot vs Target-Encoding Compression proving collapsing a `k`-level sparse categorical feature (`1 < k`) to 1 scalar target-encoded coordinate eliminates `k - 1` dummy columns with `1 ≤ k - 1`, `k - 1 < k`, and `(k - 1) + 1 = k`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sparse-Categorical Target-Encoding Cardinality-Collapse Savings Identity) (`0/0/0`):** exact arithmetic audit (`d2a9e8f0c45a699b`).
