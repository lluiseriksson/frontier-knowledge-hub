# Sweep #22172 — Recovering Predictions without Regretting Decisions: A Cone-constrained Prediction Recovery for Decision-Focused Learning (`arXiv:2612.10859`, Cycle #2385)

- **Date:** 2026-12-09
- **Paper:** *Recovering Predictions without Regretting Decisions: A Cone-constrained Prediction Recovery for Decision-Focused Learning*, `arXiv:2612.10859` (`Cone-Constrained Decision-Focused Learning & Regret Recovery (cs.LG)`)
- **Contribution:** [#20121 — `contributions/2026-12-09_dfl_cone_regret_bound/NOTE.md`](../contributions/2026-12-09_dfl_cone_regret_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22202` | **Verifier SHA-256:** `4248451c730696fa04462fd047f56b5386284a48ce61151ca023163dd4c25439`
- **Verification:** **CLEAN PASS** — `python -W error verify_dfl_cone_regret_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DflConeRegretBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q normal-cone optimality, irreducible error lower bound, and convex QP recovery checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_lagrange_id, cauchy_dot2_bound, and regret_zero_of_irr_zero (ALL_ZERO_BAD)
