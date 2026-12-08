# Sweep #21154 — Ramsey Taxation and Public Debt in Continuous Time (`arXiv:2612.11165`, Cycle #2257)

- **Date:** 2026-12-08
- **Paper:** *Ramsey Taxation and Public Debt in Continuous Time*, `arXiv:2612.11165` (`Continuous-Time Ramsey Taxation & Public Debt Markov Dynamics (econ.TH)`)
- **Contribution:** [#19193 — `contributions/2026-12-08_ramsey_debt_markov_generator/NOTE.md`](../contributions/2026-12-08_ramsey_debt_markov_generator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21184` | **Verifier SHA-256:** `83f93b7b489ca2e5532a61987406bbd990d67ca0b03cd54d8a8b834fa5653496`
- **Verification:** **CLEAN PASS** — `python -W error verify_ramsey_debt_markov_generator.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RamseyDebtMarkovGenerator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q continuous-time Markov fiscal regimes confirming row-sum annihilation and primary-surplus debt dynamics
- Formalized 20 Init-only Lean 4.36.0 theorems including rowSum3_gen_zero, diagRate_nonpos, and debtDrift_shift_budget (ALL_ZERO_BAD)
