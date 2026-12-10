# Outbidding and Outbluffing Elite Humans: Mastering Liar's Poker via Self-Play and Reinforcement Learning (`arXiv:2612.09196`)

- **Cycle:** `#3046` | **Contrib:** `#24561` | **Sweep:** `#27282`
- **Opportunity ID:** `OPP-2026-12-10-27187`
- **Domain:** `Machine Learning & Imperfect-Information Games (cs.LG; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_liars_poker.py`](./verify_liars_poker.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43e14cb634b84c307b117f792f61ec8af13a5efeb353bcba9f3d296543ba5366`
- **Lean 4.36.0 Module:** [`LiarsPokerRL.lean`](./LiarsPokerRL.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact backward DP bidding tree count recurrence g(b,0,0) = (N-1)*(1+G_0)+1+G_1 eq:orig and rebid subtraction eq:rebid, indicator IS advantage variance Var[Ahat] = ((1-pi)/pi)*A^2, and NeuRD vs PG update magnitude eq:tabular_updates.

- Verified 3 exact-Q/combinatorial suites covering bidding game tree telescoping recurrences, IS advantage variance equalities, and policy gradient comparisons
- Formalized 20 Init-only Lean 4.36.0 theorems including liars_poker_orig_minus_rebid, is_variance_cleared_identity, and pg_le_neurd_magnitude (ALL_ZERO_BAD)
