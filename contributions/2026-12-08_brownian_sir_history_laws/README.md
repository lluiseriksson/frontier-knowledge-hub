# History Laws and Comparison Principles in Brownian SIR Epidemics (`arXiv:2612.11572`)

Pure-stdlib exact rational probability verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of enriched history laws and martingale comparison principles in Brownian SIR (arXiv:2612.11572):

- Exact discrete-horizon martingale expectation conservation $\mathbb{E}[M_t(\theta)] = 1$ and algebraic Hellinger–TV bounds $\mathrm{TV}^2 \le H^2(P_1, P_2) = 2(1 - A)$.
- Discovery-deficit threshold equivalence $|D_t / n(t) - 1| \ge \varepsilon$ and monotonic survival inequalities.

## Files
- `verify_brownian_sir_history_laws.py` — pure-stdlib zero-float likelihood & Hellinger verifier.
- `lean/BrownianSirHistoryLaws.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
