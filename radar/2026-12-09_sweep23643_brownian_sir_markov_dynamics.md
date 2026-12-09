# Sweep #23643 — Intrinsic well-posedness and strong Markov dynamics of Brownian SIR epidemics (`arXiv:2612.10591`, Cycle #2522)

- **Date:** 2026-12-09
- **Paper:** *Intrinsic well-posedness and strong Markov dynamics of Brownian SIR epidemics*, `arXiv:2612.10591` (`Brownian SIR Epidemics, Strong Markov Stopping & Encounter Times (math.PR)`)
- **Contribution:** [#21412 — `contributions/2026-12-09_brownian_sir_markov_dynamics/NOTE.md`](../contributions/2026-12-09_brownian_sir_markov_dynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23548` | **Verifier SHA-256:** `92b9e547c6c93e139a94b1194295131ab4cf0951de09e542ef481c8926fa18d9`
- **Verification:** **CLEAN PASS** — `python -W error verify_brownian_sir_markov_dynamics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BrownianSirMarkovDynamics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SIR record interval durations, nested [-R, R]^d spatial box containment, and rate-regime ordering checks
- Formalized 20 Init-only Lean 4.36.0 theorems including box_containment_monotone, lifespan_pos, and sir_pop_ge_susceptible (ALL_ZERO_BAD)
