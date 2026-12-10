# Stochastic Matchings and Maximality (`arXiv:2612.09257`)

- **Cycle:** `#3032` | **Contrib:** `#24547` | **Sweep:** `#27268`
- **Opportunity ID:** `OPP-2026-12-10-27173`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_stochastic_matchings.py`](./verify_stochastic_matchings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8a570f2d18ed395137592b3271a92dbf7888584ecad8051c1dc0a85e04697378`
- **Lean 4.36.0 Module:** [`StochasticMatchingsMax.lean`](./StochasticMatchingsMax.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies balanced d-regular bipartite cut inequality |delta_{H[C]}(A u B)| <= 2*|E_H(A, C_R minus B)| across all 64 pairs of C_6 clm:block-perfect-matching, adaptive residual matching geometric decay cor:log-n-adaptive-small-size, and Markov edge tail upper bounds.

- Verified 3 exact graph/combinatorial suites across all 64 subset pairs of C_6, adaptive geometric shrinkage rounds, and Markov tail thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including regular_bipartite_cut_doubled, bipartite_edge_sum_balance, and adaptive_residual_step (ALL_ZERO_BAD)
