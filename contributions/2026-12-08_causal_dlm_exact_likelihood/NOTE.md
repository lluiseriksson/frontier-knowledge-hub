# cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization (`arXiv:2612.11346`)

- **Cycle:** `#1866` | **Contrib:** `#18377` | **Sweep:** `#19873`
- **Opportunity ID:** `OPP-2026-12-08-19903`
- **Domain:** `Diffusion Language Models & RL (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_causal_dlm_exact_likelihood.py`](./verify_causal_dlm_exact_likelihood.py) — `CHECKS=35`, `OVERALL: ALL PASS`, `CERT_SHA256=0a35546b8e75c2ae03b37bc3c27b87fda95187d29995a9f61ac40d7000ee6f04`
- **Lean 4.36.0 Module:** [`lean/CausalDlmExactLikelihood.lean`](./lean/CausalDlmExactLikelihood.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves exact single-pass causal likelihood equivalence for semi-autoregressive DLM commit windows V(m_i) and zero-sum group-relative policy advantages.

- Verified exact Q multiplicative trajectory probability factorization across disjoint block partitions, causal mask context lengths, and zero-sum centered advantages
- Formalized 20 Init-only Lean 4.36.0 theorems for committed block additions, causal context monotonicity, and zero-sum pair advantage cancellation (ALL_ZERO_BAD)
