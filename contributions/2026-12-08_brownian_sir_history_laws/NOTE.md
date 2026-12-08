# History Laws, Susceptible Depletion, and Comparison Principles in Brownian SIR Epidemics (`arXiv:2612.11572`)

- **Cycle:** `#1781` | **Contrib:** `#18292` | **Sweep:** `#19788`
- **Opportunity ID:** `OPP-2026-12-08-19818`
- **Domain:** `Probability Theory & Stochastic Epidemics (math.PR)`
- **Python Verifier (`-W error`):** [`verify_brownian_sir_history_laws.py`](./verify_brownian_sir_history_laws.py) — `CHECKS=45`, `OVERALL: ALL PASS`, `CERT_SHA256=f8379bd25d53929100fc7cd927ecf1ca53b8eda57d9e98c4c96be0ca9bfb23b3`
- **Lean 4.36.0 Module:** [`lean/BrownianSirHistoryLaws.lean`](./lean/BrownianSirHistoryLaws.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes enriched Poisson-packet affinity e^{-I_t/2}, mean-one likelihood martingales M_t(theta), and all-real-time discovery deviation tails P(|D_t/n(t) - 1| >= eps) <= 4 e^{-c_eps m}.

- Verified exact discrete-horizon martingale expectation conservation E[M_t]=1, rational Pythagorean Hellinger-TV inequalities, and deviation band equivalences
- Formalized 20 Init-only Lean 4.36.0 theorems for Hellinger affinity nonnegativity, deviation interval width 2*n*epsNum, and martingale probability conservation (ALL_ZERO_BAD)
