# Sweep #22144 — PR-Agent: A Collaborative Multi-Agent System with Proposal-to-Resolution Reasoning for Few-Shot Medical Image Segmentation (`arXiv:2612.10922`, Cycle #2357)

- **Date:** 2026-12-09
- **Paper:** *PR-Agent: A Collaborative Multi-Agent System with Proposal-to-Resolution Reasoning for Few-Shot Medical Image Segmentation*, `arXiv:2612.10922` (`Few-Shot Medical Image Segmentation & Prototype Prompt Reasoning (cs.CV)`)
- **Contribution:** [#20093 — `contributions/2026-12-09_pr_agent_masked_prototype/NOTE.md`](../contributions/2026-12-09_pr_agent_masked_prototype/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22174` | **Verifier SHA-256:** `04b9c6349b02379f7c92ed3176965030c798d444feefa354da3bce866703fc8c`
- **Verification:** **CLEAN PASS** — `python -W error verify_pr_agent_masked_prototype.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrAgentMaskedPrototype.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q masked foreground prototype centroid, binary label partition, and mask idempotence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including protoNum2_ge_min, label_pair_partition, and jaccard_tp_le_union (ALL_ZERO_BAD)
