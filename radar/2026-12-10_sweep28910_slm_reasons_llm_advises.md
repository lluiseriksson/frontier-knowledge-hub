# Sweep #28910 — SLM Reasons, LLM Advises: A Cost-Efficient Collaborative Reasoning Framework (`arXiv:2612.08353`, Cycle #3339)

- **Date:** 2026-12-10
- **Paper:** *SLM Reasons, LLM Advises: A Cost-Efficient Collaborative Reasoning Framework*, `arXiv:2612.08353` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#25924 — `contributions/2026-12-10_slm_reasons_llm_advises/NOTE.md`](../contributions/2026-12-10_slm_reasons_llm_advises/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28815` | **Verifier SHA-256:** `dacd7c52237695f1f4d9fc211bc350b9861526815200581a590739f6ecc48002`
- **Verification:** **CLEAN PASS** — `python -W error verify_slm_reasons_llm_advises.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SlmReasonsLlmAdvises.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q collaborative-reasoning suites confirming CGS mean bracketing 3/4, DPO margin monotonicity, and 59/70 compute cost reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including dpo_margin_monotone, ratio_shift_invariant, and rejected_preferred_swap (ALL_ZERO_BAD)
