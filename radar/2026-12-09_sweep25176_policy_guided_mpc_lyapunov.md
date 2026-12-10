# Sweep #25176 — Policy-Guided Model Predictive Control (`arXiv:2612.10043`, Cycle #2720)

- **Date:** 2026-12-09
- **Paper:** *Policy-Guided Model Predictive Control*, `arXiv:2612.10043` (`Systems and Control, Policy-Guided Model Predictive Control (eess.SY)`)
- **Contribution:** [#22740 — `contributions/2026-12-09_policy_guided_mpc_lyapunov/NOTE.md`](../contributions/2026-12-09_policy_guided_mpc_lyapunov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25081` | **Verifier SHA-256:** `dfde1f6bcca0932a998ca0d8665d36674d5f99eab3ad1c5f258ab59bcd3d5345`
- **Verification:** **CLEAN PASS** — `python -W error verify_policy_guided_mpc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PolicyGuidedMpcLyapunov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering shifted MPC horizon inequalities (N=2..4), contractive Bellman fixed points, and monotone discounts
- Formalized 20 Init-only Lean 4.36.0 theorems including shifted2_cost_decrease_of_clf, bellmanStep_fixed_point_gap, and lyapunov_drop_pos (ALL_ZERO_BAD)
