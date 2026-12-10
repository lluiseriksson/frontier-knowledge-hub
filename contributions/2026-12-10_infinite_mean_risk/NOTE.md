# One Pays for All: Mutually Beneficial Risk Sharing for Infinite-Mean Losses (`arXiv:2612.09081`)

- **Cycle:** `#3083` | **Contrib:** `#24973` | **Sweep:** `#27764`
- **Opportunity ID:** `OPP-2026-12-10-27669`
- **Domain:** `Probability Theory (math.PR)`
- **Python Verifier (`-W error`):** [`verify_infinite_mean_risk.py`](./verify_infinite_mean_risk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3fe0eee5c8380a0f75d2d6788408ad03a5fe0f162bb1f070233f827987cd7a9d`
- **Lean 4.36.0 Module:** [`InfiniteMeanRiskSharing.lean`](./InfiniteMeanRiskSharing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies compound-sum pooling reduction P(Y_j > x) = P(S_n > x)/n lem:reduction, finite-mean convex-order variance identity Var(X) + n E[X]^2 prop:finite_mean, and subadditive survival dominance thm:dominance.

- Verified 3 exact-Q risk-pooling suites confirming tail equivalence across n=3 losses, E[Y^2] - E[X^2] = (n-1)E[X]^2, and strict square-root subadditivity on Pythagorean triples
- Formalized 20 Init-only Lean 4.36.0 theorems including second_moment_pool_identity, finite_mean_convex_order_gap, and subadditive_pythagorean_strict (ALL_ZERO_BAD)
