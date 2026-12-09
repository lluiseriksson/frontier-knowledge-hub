# Kalman-Based Policy Optimization Algorithms: Theory, Convergence, and Empirical Comparisons (`arXiv:2612.10100`)

- **Cycle:** `#2698` | **Contrib:** `#22303` | **Sweep:** `#24709`
- **Opportunity ID:** `OPP-2026-12-09-24614`
- **Domain:** `Machine Learning & Reinforcement Learning, Kalman Policy Optimization (cs.LG, cs.AI, cs.RO)`
- **Python Verifier (`-W error`):** [`verify_kalman_policy_gradient_equiv.py`](./verify_kalman_policy_gradient_equiv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=10fab570ac8903bcbf1ff480a0ce4b75022bfe69f43647c35f1d4aab53b42e63`
- **Lean 4.36.0 Module:** [`lean/KalmanPolicyGradientEquiv.lean`](./lean/KalmanPolicyGradientEquiv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact trajectory equivalence KPG == Online NPG under 1 - lam_i = beta_{i-1}/beta_i - beta_{i-1} and Fisher invariant beta_i * P_i^{-1} = F_bar_i.

- Verified 3 exact-Q KPG vs Online NPG parameter & Fisher matrix trajectory equivalences across multi-step exact rational schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including fisher_convex_bounds, kpg_npg_step_cross_mult, and natural_grad_quadratic_form_nonneg (ALL_ZERO_BAD)
