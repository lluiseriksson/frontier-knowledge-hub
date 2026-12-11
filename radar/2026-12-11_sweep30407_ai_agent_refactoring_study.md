# Sweep #30407 — How AI Agents Refactor, and How We Perceive It (`arXiv:2612.17282`, Cycle #3501)

- **Date:** 2026-12-11
- **Paper:** *How AI Agents Refactor, and How We Perceive It*, `arXiv:2612.17282` (`Software Engineering (cs.SE)`)
- **Contribution:** [#27256 — `contributions/2026-12-11_ai_agent_refactoring_study/NOTE.md`](../contributions/2026-12-11_ai_agent_refactoring_study/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30312` | **Verifier SHA-256:** `b86b5ede69e5c9db4cc849285f17cf0467b704d76ad76f9a5d548be09a2dd298`
- **Verification:** **CLEAN PASS** — `python -W error verify_ai_agent_refactoring_study.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AiAgentRefactoringStudy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q empirical-SE suites confirming 11,345-PR / 5-agent cohort partitioning, F1 <= (P+R)/2 inequality, and Jaccard pattern overlap conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including harmonic_le_arithmetic_cleared, jaccard_union_partition, and human_plus_agents_total (ALL_ZERO_BAD)
