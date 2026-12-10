# Forensic Localization in LLM Multi-Agent Systems (`arXiv:2612.09438`)

- **Cycle:** `#2956` | **Contrib:** `#24101` | **Sweep:** `#26747`
- **Opportunity ID:** `OPP-2026-12-10-26652`
- **Domain:** `AI Safety & Multi-Agent Forensics (cs.CR; cs.AI; cs.DC)`
- **Python Verifier (`-W error`):** [`verify_forensic_llm.py`](./verify_forensic_llm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=80952dc24ba6e7e3b36fc81335f774f776733d378706c30d1e5a82133b6638c5`
- **Lean 4.36.0 Module:** [`ForensicLLMMultiAgent.lean`](./ForensicLLMMultiAgent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hierarchical localization accuracy nesting ACC_unit <= ACC_module <= ACC_agent, FNR/FPR confusion conservation, and symmetric-difference accuracy complement DACC = 1 - alpha*FNR - beta*FPR over arbitrary agent/unit sets.

- Verified 3 exact-Q suites covering hierarchical ACC nesting, symmetric-difference FNR/FPR decomposition, and ASR/UACC bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including unit_implies_agent, confusion_total_balance, and dacc_exact_complement (ALL_ZERO_BAD)
