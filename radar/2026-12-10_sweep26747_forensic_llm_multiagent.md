# Sweep #26747 — Forensic Localization in LLM Multi-Agent Systems (`arXiv:2612.09438`, Cycle #2956)

- **Date:** 2026-12-10
- **Paper:** *Forensic Localization in LLM Multi-Agent Systems*, `arXiv:2612.09438` (`AI Safety & Multi-Agent Forensics (cs.CR; cs.AI; cs.DC)`)
- **Contribution:** [#24101 — `contributions/2026-12-10_forensic_llm_multiagent/NOTE.md`](../contributions/2026-12-10_forensic_llm_multiagent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26652` | **Verifier SHA-256:** `80952dc24ba6e7e3b36fc81335f774f776733d378706c30d1e5a82133b6638c5`
- **Verification:** **CLEAN PASS** — `python -W error verify_forensic_llm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ForensicLLMMultiAgent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering hierarchical ACC nesting, symmetric-difference FNR/FPR decomposition, and ASR/UACC bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including unit_implies_agent, confusion_total_balance, and dacc_exact_complement (ALL_ZERO_BAD)
