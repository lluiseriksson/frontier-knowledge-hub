# SLM Reasons, LLM Advises: A Cost-Efficient Collaborative Reasoning Framework (`arXiv:2612.08353`)

- **Cycle:** `#3339` | **Contrib:** `#25924` | **Sweep:** `#28910`
- **Opportunity ID:** `OPP-2026-12-10-28815`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_slm_reasons_llm_advises.py`](./verify_slm_reasons_llm_advises.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dacd7c52237695f1f4d9fc211bc350b9861526815200581a590739f6ecc48002`
- **Lean 4.36.0 Module:** [`SlmReasonsLlmAdvises.lean`](./SlmReasonsLlmAdvises.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies token-averaged Confidence Gain Score CGS = 3/4 bracketed by token extrema (eq:cgs), strict DPO preference margin monotonicity 4/5 < 1 (eq:dpo), and collaborative routing cost 22 vs 140 yielding 59/70 token cost savings.

- Verified 3 exact-Q collaborative-reasoning suites confirming CGS mean bracketing 3/4, DPO margin monotonicity, and 59/70 compute cost reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including dpo_margin_monotone, ratio_shift_invariant, and rejected_preferred_swap (ALL_ZERO_BAD)
