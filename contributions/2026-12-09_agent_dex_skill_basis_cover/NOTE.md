# AgentDexSpan: Spanning Dexterous Manipulation via Agent-Explored Skill Bases (`arXiv:2612.10606`)

- **Cycle:** `#2519` | **Contrib:** `#21409` | **Sweep:** `#23640`
- **Opportunity ID:** `OPP-2026-12-09-23545`
- **Domain:** `Dexterous Robot Manipulation, Compact Skill Bases & Coverage Bounds (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_agent_dex_skill_basis_cover.py`](./verify_agent_dex_skill_basis_cover.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f85b151bd66de048e405ec9be7e62be699e57b904a21ea617e5f0e1371cca072`
- **Lean 4.36.0 Module:** [`lean/AgentDexSkillBasisCover.lean`](./lean/AgentDexSkillBasisCover.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies epsilon-coverage set-basis cardinality optimization, amortized basis cost decay with horizon M, and skeleton step conservation.

- Verified 3 exact-Q compact basis coverage, amortized cost decay, and contact-skeleton step summation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cov_slack_nonneg, total_cost_ge_task, and amortized_basis_shrinks (ALL_ZERO_BAD)
