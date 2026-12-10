# Sweep #27764 — One Pays for All: Mutually Beneficial Risk Sharing for Infinite-Mean Losses (`arXiv:2612.09081`, Cycle #3083)

- **Date:** 2026-12-10
- **Paper:** *One Pays for All: Mutually Beneficial Risk Sharing for Infinite-Mean Losses*, `arXiv:2612.09081` (`Probability Theory (math.PR)`)
- **Contribution:** [#24973 — `contributions/2026-12-10_infinite_mean_risk/NOTE.md`](../contributions/2026-12-10_infinite_mean_risk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27669` | **Verifier SHA-256:** `3fe0eee5c8380a0f75d2d6788408ad03a5fe0f162bb1f070233f827987cd7a9d`
- **Verification:** **CLEAN PASS** — `python -W error verify_infinite_mean_risk.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InfiniteMeanRiskSharing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q risk-pooling suites confirming tail equivalence across n=3 losses, E[Y^2] - E[X^2] = (n-1)E[X]^2, and strict square-root subadditivity on Pythagorean triples
- Formalized 20 Init-only Lean 4.36.0 theorems including second_moment_pool_identity, finite_mean_convex_order_gap, and subadditive_pythagorean_strict (ALL_ZERO_BAD)
