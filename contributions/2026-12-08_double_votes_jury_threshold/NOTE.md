# Double votes: information aggregation and unanimity (`arXiv:2612.11471`)

- **Cycle:** `#2131` | **Contrib:** `#18797` | **Sweep:** `#20583`
- **Opportunity ID:** `OPP-2026-12-08-20613`
- **Domain:** `Jury Information Aggregation & Voting Equilibria (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_double_votes_jury_threshold.py`](./verify_double_votes_jury_threshold.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=3ef0312223afe57adb6b5b3ae15f1d39e0779a18368d154c9095b47ebd8ad612`
- **Lean 4.36.0 Module:** [`lean/DoubleVotesJuryThreshold.lean`](./lean/DoubleVotesJuryThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies full-information equivalent (FIE) double-vote quorum characterization k1 >= k* or k2 = k* and monotone continuation R(k2).

- Verified 4 exact-Q Bayesian posterior orderings across jury sizes n=3..7 and monotone second-stage binomial continuation R(k2)
- Formalized 20 Init-only Lean 4.36.0 theorems including fieExists_implies_cond, fieExists_unanimity, and stageSlack_add_k1 (ALL_ZERO_BAD)
