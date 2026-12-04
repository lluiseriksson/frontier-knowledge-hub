# DecideSQL: Probabilistic Semantic Query Processing with Decision Models: Constructive Lean 4 Universal per-row Bernoulli variance cap (`4 * a * (d - a) <= d^2`, via exact square completion `4*a*(d-a) + (d - 2*a)^2 = d^2`) proving n-row probabilistic COUNT variance is bounded by `n / 4`

- **Original Paper:** Oktie Hassanzadeh, Long Vu, Dharmashankar Subramanian, [arXiv:2612.00962](https://arxiv.org/abs/2612.00962)
- **Date (UTC):** 2026-12-04T02:34:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3446d588b9286b59`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decidesql_prob_agg.py`](src/verify_decidesql_prob_agg.py), [`lean/DecidesqlProbAgg.lean`](lean/DecidesqlProbAgg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oktie Hassanzadeh, Long Vu, Dharmashankar Subramanian ([arXiv:2612.00962](https://arxiv.org/abs/2612.00962), *DecideSQL: Probabilistic Semantic Query Processing with Decision Models*) study DecideSQL: Probabilistic Semantic Query Processing with Decision Models.

## Our Verified Contribution

1. **Universal per-row Bernoulli variance cap (`4 * a * (d - a) <= d^2`, via exact square completion `4*a*(d-a) + (d - 2*a)^2 = d^2`) proving n-row probabilistic COUNT variance is bounded by `n / 4` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DecideSQL Probabilistic Semantic Query Bernoulli Variance Bound) (Python `0/0/0`, `3446d588b9286b59`):** exact-Q/integer verification.
