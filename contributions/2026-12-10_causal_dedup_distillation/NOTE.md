# Causally De-duplicated On-Policy Distillation (`arXiv:2612.08461`)

- **Cycle:** `#3301` | **Contrib:** `#25886` | **Sweep:** `#28872`
- **Opportunity ID:** `OPP-2026-12-10-28777`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_causal_dedup_distillation.py`](./verify_causal_dedup_distillation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=04fc9461feb703d55b0e83501dc0a8e0350165f4c07a4eab45a5f99b1b72f267`
- **Lean 4.36.0 Module:** [`CausalDedupDistillation.lean`](./CausalDedupDistillation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bounded counterfactual reward difference in [-1, 1] and Monte Carlo uniform triangle error <= rho_r = 2/25 (eq:mc_uniform_bound, eq:predictor_error), strict-margin conditional recovery (prop:conditional_recovery), and causal root atlas explained ratio in [0, 1) (eq:atlas_explained_ratio).

- Verified 3 exact-Q distillation suites confirming MC+amortized triangle bound rho_r = 2/25, margin recovery, and shadow-length threshold counts
- Formalized 20 Init-only Lean 4.36.0 theorems including selector_regret_bound, strict_margin_forces_recovery, and triangle_error_upper (ALL_ZERO_BAD)
