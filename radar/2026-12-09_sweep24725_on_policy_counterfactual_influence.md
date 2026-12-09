# Sweep #24725 — On-Policy Counterfactual Influence (`arXiv:2612.10058`, Cycle #2714)

- **Date:** 2026-12-09
- **Paper:** *On-Policy Counterfactual Influence*, `arXiv:2612.10058` (`Machine Learning & AI, Counterfactual Credit Assignment (cs.LG, cs.AI)`)
- **Contribution:** [#22319 — `contributions/2026-12-09_on_policy_counterfactual_influence/NOTE.md`](../contributions/2026-12-09_on_policy_counterfactual_influence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24630` | **Verifier SHA-256:** `58a4bab8a1e836ced5aaadc08cc8b4ec961053c0652d8dcc8ba941ad7c9e4114`
- **Verification:** **CLEAN PASS** — `python -W error verify_on_policy_influence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OnPolicyCounterfactualInfluence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 4-step backward credit recursions, eta-linear inner products, and monotone nonnegative credit totals (73/20)
- Formalized 20 Init-only Lean 4.36.0 theorems including threeStepFirst_expanded, twoStepInfluence_tracin_collapse, and threeStepFirst_nonneg (ALL_ZERO_BAD)
