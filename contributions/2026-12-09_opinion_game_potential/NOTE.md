# When More Honesty Hurts: Robust Interventions in Public-Private Opinion Networks (`arXiv:2612.10514`)

- **Cycle:** `#2551` | **Contrib:** `#21441` | **Sweep:** `#23672`
- **Opportunity ID:** `OPP-2026-12-09-23577`
- **Domain:** `Algorithmic Game Theory, Opinion Networks & Potential Equilibria (cs.GT, cs.SI)`
- **Python Verifier (`-W error`):** [`verify_opinion_game_potential.py`](./verify_opinion_game_potential.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d791bf2edeabc970252402d656d43e47e68a9b0823b1e4faec54e6910c100b7e`
- **Lean 4.36.0 Module:** [`lean/OpinionGamePotential.lean`](./lean/OpinionGamePotential.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact potential best-response difference Phi(-x_i,x_{-i})-Phi(x) = x_i H_i(x), Tarski extremal ordering x^-(S)<=x^-(T)<=x^+(T), and nonneg disagreement cost.

- Verified 3 exact-Q exact potential gain identity, Tarski comparative statics ordering, and social disagreement bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including flip_gain_sign_neg, tarski_extremal_monotone, and disagreement_cost_nonneg (ALL_ZERO_BAD)
