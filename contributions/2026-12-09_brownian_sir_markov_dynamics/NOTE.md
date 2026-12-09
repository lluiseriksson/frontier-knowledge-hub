# Intrinsic well-posedness and strong Markov dynamics of Brownian SIR epidemics (`arXiv:2612.10591`)

- **Cycle:** `#2522` | **Contrib:** `#21412` | **Sweep:** `#23643`
- **Opportunity ID:** `OPP-2026-12-09-23548`
- **Domain:** `Brownian SIR Epidemics, Strong Markov Stopping & Encounter Times (math.PR)`
- **Python Verifier (`-W error`):** [`verify_brownian_sir_markov_dynamics.py`](./verify_brownian_sir_markov_dynamics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92b9e547c6c93e139a94b1194295131ab4cf0951de09e542ef481c8926fa18d9`
- **Lean 4.36.0 Module:** [`lean/BrownianSirMarkovDynamics.lean`](./lean/BrownianSirMarkovDynamics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies truncated infection-death record ordering, monotone [-R, R]^d encounter box nesting, and critical infection rate regimes.

- Verified 3 exact-Q SIR record interval durations, nested [-R, R]^d spatial box containment, and rate-regime ordering checks
- Formalized 20 Init-only Lean 4.36.0 theorems including box_containment_monotone, lifespan_pos, and sir_pop_ge_susceptible (ALL_ZERO_BAD)
