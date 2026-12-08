# Ramsey Taxation and Public Debt in Continuous Time (`arXiv:2612.11165`)

- **Cycle:** `#2257` | **Contrib:** `#19193` | **Sweep:** `#21154`
- **Opportunity ID:** `OPP-2026-12-08-21184`
- **Domain:** `Continuous-Time Ramsey Taxation & Public Debt Markov Dynamics (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_ramsey_debt_markov_generator.py`](./verify_ramsey_debt_markov_generator.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=83f93b7b489ca2e5532a61987406bbd990d67ca0b03cd54d8a8b834fa5653496`
- **Lean 4.36.0 Module:** [`lean/RamseyDebtMarkovGenerator.lean`](./lean/RamseyDebtMarkovGenerator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies continuous-time Markov Q-generator zero row-sum conservation q_ii + sum_{j!=i} q_ij = 0 and public debt drift r*b + netInc - cons.

- Verified 3 exact-Q continuous-time Markov fiscal regimes confirming row-sum annihilation and primary-surplus debt dynamics
- Formalized 20 Init-only Lean 4.36.0 theorems including rowSum3_gen_zero, diagRate_nonpos, and debtDrift_shift_budget (ALL_ZERO_BAD)
