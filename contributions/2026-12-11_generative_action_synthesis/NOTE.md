# Generative Action Synthesis: Inferring Robot Actions from Kinematic Demonstrations (`arXiv:2612.17334`)

- **Cycle:** `#3458` | **Contrib:** `#27213` | **Sweep:** `#30364`
- **Opportunity ID:** `OPP-2026-12-11-30269`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_generative_action_synthesis.py`](./verify_generative_action_synthesis.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=44a51c444fb6414658f070a0a24c88eee850cee10d1535c23c62dcb945366009`
- **Lean 4.36.0 Module:** [`GenerativeActionSynthesis.lean`](./GenerativeActionSynthesis.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies command-state residual reconstruction a_t = s_t + r_t (eq:residual) distinguishing free-space zero offsets from contact force deltas, 4-term retargeting IK cost (eq:rt_ik), and exact inequality 0 <= Success <= Progress <= 1 with Beta(S+1, F+1) posterior mean.

- Verified 3 exact-Q dexterous-action suites confirming command-residual reconstruction, 4-term IK cost & flow interpolation, and Success <= Progress with Laplace posterior
- Formalized 20 Init-only Lean 4.36.0 theorems including action_residual_reconstructs, bayesian_posterior_mean_pos, and ik_objective_four_terms_nonneg (ALL_ZERO_BAD)
