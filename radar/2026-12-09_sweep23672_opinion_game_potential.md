# Sweep #23672 — When More Honesty Hurts: Robust Interventions in Public-Private Opinion Networks (`arXiv:2612.10514`, Cycle #2551)

- **Date:** 2026-12-09
- **Paper:** *When More Honesty Hurts: Robust Interventions in Public-Private Opinion Networks*, `arXiv:2612.10514` (`Algorithmic Game Theory, Opinion Networks & Potential Equilibria (cs.GT, cs.SI)`)
- **Contribution:** [#21441 — `contributions/2026-12-09_opinion_game_potential/NOTE.md`](../contributions/2026-12-09_opinion_game_potential/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23577` | **Verifier SHA-256:** `d791bf2edeabc970252402d656d43e47e68a9b0823b1e4faec54e6910c100b7e`
- **Verification:** **CLEAN PASS** — `python -W error verify_opinion_game_potential.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OpinionGamePotential.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exact potential gain identity, Tarski comparative statics ordering, and social disagreement bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including flip_gain_sign_neg, tarski_extremal_monotone, and disagreement_cost_nonneg (ALL_ZERO_BAD)
