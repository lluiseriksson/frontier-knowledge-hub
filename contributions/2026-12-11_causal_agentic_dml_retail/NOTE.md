# From Predicting to Deciding: A Causal Agentic Framework for Conversational Intervention Analysis in Retail (`arXiv:2612.15411`)

- **Cycle:** `#3430` | **Contrib:** `#26800` | **Sweep:** `#29891`
- **Opportunity ID:** `OPP-2026-12-11-29796`
- **Domain:** `Machine Learning (cs.LG); Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_causal_agentic_dml_retail.py`](./verify_causal_agentic_dml_retail.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e3e11501bce31ae278ff04d88b79c9fba6a53ef67f40c3298eaa77f9eb2c51c1`
- **Lean 4.36.0 Module:** [`CausalAgenticDmlRetail.lean`](./CausalAgenticDmlRetail.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Robinson/DML orthogonal moment score E[(Y_tilde - tau*T_tilde)*T_tilde] = 0 & exact Neyman nuisance-perturbation orthogonality (eq:tau-star, eq:moment), backdoor adjustment canceling holiday confounding bias (eq:backdoor), and refutation invariance.

- Verified 3 exact-Q causal-inference suites confirming DML tau=2 exact recovery, backdoor deconfounding vs naive bias, and Neyman first-order nuisance immunity
- Formalized 20 Init-only Lean 4.36.0 theorems including robinson_orthogonal_score_zero_at_true, neyman_orthogonality_nuisance_shift, and backdoor_corroboration_gap (ALL_ZERO_BAD)
