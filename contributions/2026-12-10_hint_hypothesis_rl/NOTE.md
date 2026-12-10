# Every Hint Is a Hypothesis: Teaching Reasoning Without Imitation (`arXiv:2612.09090`)

- **Cycle:** `#3076` | **Contrib:** `#24966` | **Sweep:** `#27757`
- **Opportunity ID:** `OPP-2026-12-10-27662`
- **Domain:** `Computer Vision & Machine Learning (cs.CV; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_hint_hypothesis_rl.py`](./verify_hint_hypothesis_rl.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fc7754942a55ede4e5ae6b7f5386e07c52f09a77b902bbc4a0d7b3a2a8a910ca`
- **Lean 4.36.0 Module:** [`HintHypothesisRL.lean`](./HintHypothesisRL.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prefix-departure probability conservation sum m_j = 1 - W eq:departure, LOO vs split estimator variance gap prop:N-precision/eq:svarrloo, and E[N_long] <= 2 eq:rows.

- Verified 3 exact-Q RL credit-assignment suites confirming telescoping departure masses, strictly positive Var(g_LOO) - Var(g_split) quadratic coefficients, and Bernoulli variance bound <= 2
- Formalized 20 Init-only Lean 4.36.0 theorems including departure_mass_three_steps, nlong_upper_bound_cleared, and c_e_coeff_identity_cleared (ALL_ZERO_BAD)
