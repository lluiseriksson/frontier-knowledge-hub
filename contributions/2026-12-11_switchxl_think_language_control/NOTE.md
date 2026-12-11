# SwitchXL-Think - Pick Any Language of Thought: A Cold-Start Recipe for Switchable Reasoning Languages in LLMs (`arXiv:2612.15396`)

- **Cycle:** `#3442` | **Contrib:** `#27197` | **Sweep:** `#30348`
- **Opportunity ID:** `OPP-2026-12-11-30253`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_switchxl_think_language_control.py`](./verify_switchxl_think_language_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2fb2b619955e268cfd3a3c4b6f5ef9dc7def73dc7fbdbf565b52a15aa2fe199c`
- **Lean 4.36.0 Module:** [`SwitchxlThinkLanguageControl.lean`](./SwitchxlThinkLanguageControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ReasonXL Cartesian cold-start dataset scaling (4,000 * 5 * 5 = 100K examples, 8 eval languages including 3 unseen), 5x5 CoT-tag compliance matrix (mean 239/250 > 90%) orthogonal to answer language, and SFT format-cost RL recovery margin.

- Verified 3 exact-Q controllable-CoT suites confirming 100K Cartesian grid scaling, 239/250 CoT-language compliance independent of prompt language, and +10% RL recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including sft_dataset_hundred_k, cold_start_rl_recovery, and cot_tag_compliance_above_90 (ALL_ZERO_BAD)
