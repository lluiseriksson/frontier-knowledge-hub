# Sweep #2582 — DecideSQL: Probabilistic Semantic Query Processing with Decision Models: Constructive Lean 4 Universal per-row Bernoulli variance cap (`4 * a * (d - a) <= d^2`, via exact square completion `4*a*(d-a) + (d - 2*a)^2 = d^2`) proving n-row probabilistic COUNT variance is bounded by `n / 4` (`arXiv:2612.00962`)

- **Date (UTC):** 2026-12-04T02:34:14Z
- **Original author(s):** Oktie Hassanzadeh, Long Vu, Dharmashankar Subramanian ([arXiv:2612.00962](https://arxiv.org/abs/2612.00962))
- **Contribution:** `contributions/2026-12-03_decidesql-prob-agg-lean` (#2507)
- **Verification:** Python `0/0/0` (`3446d588b9286b59`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal per-row Bernoulli variance cap (`4 * a * (d - a) <= d^2`, via exact square completion `4*a*(d-a) + (d - 2*a)^2 = d^2`) proving n-row probabilistic COUNT variance is bounded by `n / 4` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DecideSQL Probabilistic Semantic Query Bernoulli Variance Bound) (`0/0/0`):** exact arithmetic audit (`3446d588b9286b59`).
