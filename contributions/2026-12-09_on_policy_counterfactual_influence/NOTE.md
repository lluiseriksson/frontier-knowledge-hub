# On-Policy Counterfactual Influence (`arXiv:2612.10058`)

- **Cycle:** `#2714` | **Contrib:** `#22319` | **Sweep:** `#24725`
- **Opportunity ID:** `OPP-2026-12-09-24630`
- **Domain:** `Machine Learning & AI, Counterfactual Credit Assignment (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_on_policy_influence.py`](./verify_on_policy_influence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=58a4bab8a1e836ced5aaadc08cc8b4ec961053c0652d8dcc8ba941ad7c9e4114`
- **Lean 4.36.0 Module:** [`lean/OnPolicyCounterfactualInfluence.lean`](./lean/OnPolicyCounterfactualInfluence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies backward counterfactual influence recursion I_k = D_k + sum s(k,k')*I_{k'}, Direct/TracIn collapse, and nonnegative propagation.

- Verified 3 exact-Q suites over 4-step backward credit recursions, eta-linear inner products, and monotone nonnegative credit totals (73/20)
- Formalized 20 Init-only Lean 4.36.0 theorems including threeStepFirst_expanded, twoStepInfluence_tracin_collapse, and threeStepFirst_nonneg (ALL_ZERO_BAD)
