# How AI Agents Refactor, and How We Perceive It (`arXiv:2612.17282`)

- **Cycle:** `#3501` | **Contrib:** `#27256` | **Sweep:** `#30407`
- **Opportunity ID:** `OPP-2026-12-11-30312`
- **Domain:** `Software Engineering (cs.SE)`
- **Python Verifier (`-W error`):** [`verify_ai_agent_refactoring_study.py`](./verify_ai_agent_refactoring_study.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b86b5ede69e5c9db4cc849285f17cf0467b704d76ad76f9a5d548be09a2dd298`
- **Lean 4.36.0 Module:** [`AiAgentRefactoringStudy.lean`](./AiAgentRefactoringStudy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies AIDev refactoring PR study structure (11,345 PRs across humans and 5 AI coding agents: OpenAI Codex, Devin, GitHub Copilot, Cursor, Claude Code across 4 RQs and top 20 patterns), harmonic-vs-arithmetic F1 bounds, and exact Jaccard pattern overlap.

- Verified 3 exact-Q empirical-SE suites confirming 11,345-PR / 5-agent cohort partitioning, F1 <= (P+R)/2 inequality, and Jaccard pattern overlap conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including harmonic_le_arithmetic_cleared, jaccard_union_partition, and human_plus_agents_total (ALL_ZERO_BAD)
