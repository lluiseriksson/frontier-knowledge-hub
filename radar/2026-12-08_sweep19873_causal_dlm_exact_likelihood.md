# Sweep #19873 — cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization (`arXiv:2612.11346`, Cycle #1866)

- **Date:** 2026-12-08
- **Paper:** *cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization*, `arXiv:2612.11346` (`Diffusion Language Models & RL (cs.CL)`)
- **Contribution:** [#18377 — `contributions/2026-12-08_causal_dlm_exact_likelihood/NOTE.md`](../contributions/2026-12-08_causal_dlm_exact_likelihood/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19903` | **Verifier SHA-256:** `0a35546b8e75c2ae03b37bc3c27b87fda95187d29995a9f61ac40d7000ee6f04`
- **Verification:** **CLEAN PASS** — `python -W error verify_causal_dlm_exact_likelihood.py` -> `CHECKS=35`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CausalDlmExactLikelihood.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q multiplicative trajectory probability factorization across disjoint block partitions, causal mask context lengths, and zero-sum centered advantages
- Formalized 20 Init-only Lean 4.36.0 theorems for committed block additions, causal context monotonicity, and zero-sum pair advantage cancellation (ALL_ZERO_BAD)
