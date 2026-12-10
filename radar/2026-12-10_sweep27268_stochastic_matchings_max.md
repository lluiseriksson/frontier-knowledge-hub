# Sweep #27268 — Stochastic Matchings and Maximality (`arXiv:2612.09257`, Cycle #3032)

- **Date:** 2026-12-10
- **Paper:** *Stochastic Matchings and Maximality*, `arXiv:2612.09257` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#24547 — `contributions/2026-12-10_stochastic_matchings_max/NOTE.md`](../contributions/2026-12-10_stochastic_matchings_max/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27173` | **Verifier SHA-256:** `8a570f2d18ed395137592b3271a92dbf7888584ecad8051c1dc0a85e04697378`
- **Verification:** **CLEAN PASS** — `python -W error verify_stochastic_matchings.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StochasticMatchingsMax.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact graph/combinatorial suites across all 64 subset pairs of C_6, adaptive geometric shrinkage rounds, and Markov tail thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including regular_bipartite_cut_doubled, bipartite_edge_sum_balance, and adaptive_residual_step (ALL_ZERO_BAD)
