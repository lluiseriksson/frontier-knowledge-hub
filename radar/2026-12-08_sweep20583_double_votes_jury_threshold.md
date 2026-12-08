# Sweep #20583 — Double votes: information aggregation and unanimity (`arXiv:2612.11471`, Cycle #2131)

- **Date:** 2026-12-08
- **Paper:** *Double votes: information aggregation and unanimity*, `arXiv:2612.11471` (`Jury Information Aggregation & Voting Equilibria (econ.TH)`)
- **Contribution:** [#18797 — `contributions/2026-12-08_double_votes_jury_threshold/NOTE.md`](../contributions/2026-12-08_double_votes_jury_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20613` | **Verifier SHA-256:** `3ef0312223afe57adb6b5b3ae15f1d39e0779a18368d154c9095b47ebd8ad612`
- **Verification:** **CLEAN PASS** — `python -W error verify_double_votes_jury_threshold.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DoubleVotesJuryThreshold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q Bayesian posterior orderings across jury sizes n=3..7 and monotone second-stage binomial continuation R(k2)
- Formalized 20 Init-only Lean 4.36.0 theorems including fieExists_implies_cond, fieExists_unanimity, and stageSlack_add_k1 (ALL_ZERO_BAD)
