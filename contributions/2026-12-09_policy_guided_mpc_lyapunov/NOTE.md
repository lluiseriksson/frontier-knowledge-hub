# Policy-Guided Model Predictive Control (`arXiv:2612.10043`)

- **Cycle:** `#2720` | **Contrib:** `#22740` | **Sweep:** `#25176`
- **Opportunity ID:** `OPP-2026-12-09-25081`
- **Domain:** `Systems and Control, Policy-Guided Model Predictive Control (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_policy_guided_mpc.py`](./verify_policy_guided_mpc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dfde1f6bcca0932a998ca0d8665d36674d5f99eab3ad1c5f258ab59bcd3d5345`
- **Lean 4.36.0 Module:** [`lean/PolicyGuidedMpcLyapunov.lean`](./lean/PolicyGuidedMpcLyapunov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shifted policy-guided MPC cost decrease under terminal CLF inequality, Bellman fixed point, and discount monotonicity.

- Verified 3 exact-Q suites covering shifted MPC horizon inequalities (N=2..4), contractive Bellman fixed points, and monotone discounts
- Formalized 20 Init-only Lean 4.36.0 theorems including shifted2_cost_decrease_of_clf, bellmanStep_fixed_point_gap, and lyapunov_drop_pos (ALL_ZERO_BAD)
