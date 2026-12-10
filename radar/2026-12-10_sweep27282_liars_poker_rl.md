# Sweep #27282 — Outbidding and Outbluffing Elite Humans: Mastering Liar's Poker via Self-Play and Reinforcement Learning (`arXiv:2612.09196`, Cycle #3046)

- **Date:** 2026-12-10
- **Paper:** *Outbidding and Outbluffing Elite Humans: Mastering Liar's Poker via Self-Play and Reinforcement Learning*, `arXiv:2612.09196` (`Machine Learning & Imperfect-Information Games (cs.LG; cs.AI)`)
- **Contribution:** [#24561 — `contributions/2026-12-10_liars_poker_rl/NOTE.md`](../contributions/2026-12-10_liars_poker_rl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27187` | **Verifier SHA-256:** `43e14cb634b84c307b117f792f61ec8af13a5efeb353bcba9f3d296543ba5366`
- **Verification:** **CLEAN PASS** — `python -W error verify_liars_poker.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LiarsPokerRL.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/combinatorial suites covering bidding game tree telescoping recurrences, IS advantage variance equalities, and policy gradient comparisons
- Formalized 20 Init-only Lean 4.36.0 theorems including liars_poker_orig_minus_rebid, is_variance_cleared_identity, and pg_le_neurd_magnitude (ALL_ZERO_BAD)
