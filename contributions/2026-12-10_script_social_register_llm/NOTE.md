# When English Says Only You: Script and Social Register in LLM Generation (`arXiv:2612.15419`)

- **Cycle:** `#3423` | **Contrib:** `#26793` | **Sweep:** `#29884`
- **Opportunity ID:** `OPP-2026-12-10-29789`
- **Domain:** `Computation and Language (cs.CL); Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_script_social_register_llm.py`](./verify_script_social_register_llm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=61fc45d3179677219a3d874f6c40ff57a8b4a297281d8892dedb7773968f53b0`
- **Lean 4.36.0 Module:** [`ScriptSocialRegisterLlm.lean`](./ScriptSocialRegisterLlm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies context register sensitivity A_s = E[R | respectful, s] - E[R | familiar, s] & script shift delta = A_Roman - A_Native across 242*3 = 726 frame-contexts, exact Cohen's kappa <= 1 with pooled judge-human gap > 0.10, and uniform familiarity gain across 7 languages.

- Verified 3 exact-Q LLM-sociolinguistics suites confirming script sensitivity shift delta, Cohen's kappa judge-human gap > 0.10, and 7-language familiarity increase
- Formalized 20 Init-only Lean 4.36.0 theorems including sensitivity_loss_delta_neg, cohen_kappa_le_one, and frames_contexts_product (ALL_ZERO_BAD)
