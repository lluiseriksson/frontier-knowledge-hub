# Sweep #29884 — When English Says Only You: Script and Social Register in LLM Generation (`arXiv:2612.15419`, Cycle #3423)

- **Date:** 2026-12-10
- **Paper:** *When English Says Only You: Script and Social Register in LLM Generation*, `arXiv:2612.15419` (`Computation and Language (cs.CL); Artificial Intelligence (cs.AI)`)
- **Contribution:** [#26793 — `contributions/2026-12-10_script_social_register_llm/NOTE.md`](../contributions/2026-12-10_script_social_register_llm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29789` | **Verifier SHA-256:** `61fc45d3179677219a3d874f6c40ff57a8b4a297281d8892dedb7773968f53b0`
- **Verification:** **CLEAN PASS** — `python -W error verify_script_social_register_llm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScriptSocialRegisterLlm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q LLM-sociolinguistics suites confirming script sensitivity shift delta, Cohen's kappa judge-human gap > 0.10, and 7-language familiarity increase
- Formalized 20 Init-only Lean 4.36.0 theorems including sensitivity_loss_delta_neg, cohen_kappa_le_one, and frames_contexts_product (ALL_ZERO_BAD)
