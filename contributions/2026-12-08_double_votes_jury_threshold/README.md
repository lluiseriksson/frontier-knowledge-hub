# Cycle #2131 — Double-Vote Jury Information Aggregation & FIE Thresholds (`arXiv:2612.11471`)

- **Paper:** Pietro Dall'Ara, *Double votes: information aggregation and unanimity*, [`arXiv:2612.11471`](https://arxiv.org/abs/2612.11471) (`econ.TH`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_double_votes_jury_threshold.py`](./verify_double_votes_jury_threshold.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DoubleVotesJuryThreshold.lean`](./lean/DoubleVotesJuryThreshold.lean)

## Verified Core Results
1. **Nondegeneracy & Threshold Interval (`thm:FIE`, `eq:nondegeneracy`):** Exact rational verification of posterior signal bounds $P(G \mid K = 0) < q < P(G \mid K = n)$ under Bayesian updating over informative binary jury signals.
2. **Symmetric Binomial Continuation Probability (`eq:distribution`, `eq:continuation-probability`):** Exact rational checks on second-stage supermajority quota $\hat{k}_2 \le n$ monotone continuation probability $R_\sigma \in [0, 1]$ cleanly across finite jury sizes $n$.
