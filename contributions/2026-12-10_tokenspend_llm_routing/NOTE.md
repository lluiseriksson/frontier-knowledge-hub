# TokenSpend: Performance--Cost Management for Multi-Model LLM Routing (`arXiv:2612.09187`)

- **Cycle:** `#3048` | **Contrib:** `#24563` | **Sweep:** `#27284`
- **Opportunity ID:** `OPP-2026-12-10-27189`
- **Domain:** `Artificial Intelligence & Machine Learning (cs.AI; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_tokenspend.py`](./verify_tokenspend.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5ee8107f70a0019b4d7d10167d6f883c9abbfbad6b90f0c309206926da2fcfc9`
- **Lean 4.36.0 Module:** [`TokenSpendLLMRouting.lean`](./TokenSpendLLMRouting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multi-model LLM routing oracle regret nonnegativity and 2*eps optimality gap U(m*) - U(m_hat) <= 2*eps eq:utilRegret, Bayesian posterior [0,1] bounds and likelihood monotonicity eq:posterior, and prompt overhead eq:adjusted-input.

- Verified 3 exact-Q routing suites covering cost-adjusted utility regret bounds, Bayes posterior monotonicity, and expected token overheads
- Formalized 20 Init-only Lean 4.36.0 theorems including routing_regret_bound_two_eps, posterior_monotone_cleared, and oracle_regret_nonneg (ALL_ZERO_BAD)
