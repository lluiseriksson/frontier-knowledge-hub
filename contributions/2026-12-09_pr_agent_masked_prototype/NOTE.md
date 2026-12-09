# PR-Agent: A Collaborative Multi-Agent System with Proposal-to-Resolution Reasoning for Few-Shot Medical Image Segmentation (`arXiv:2612.10922`)

- **Cycle:** `#2357` | **Contrib:** `#20093` | **Sweep:** `#22144`
- **Opportunity ID:** `OPP-2026-12-09-22174`
- **Domain:** `Few-Shot Medical Image Segmentation & Prototype Prompt Reasoning (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pr_agent_masked_prototype.py`](./verify_pr_agent_masked_prototype.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=04b9c6349b02379f7c92ed3176965030c798d444feefa354da3bce866703fc8c`
- **Lean 4.36.0 Module:** [`lean/PrAgentMaskedPrototype.lean`](./lean/PrAgentMaskedPrototype.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies foreground masked prototype convex enclosure p_s in [min F, max F], feature-shift equivariance, and positive/negative point prompt partition.

- Verified 3 exact-Q masked foreground prototype centroid, binary label partition, and mask idempotence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including protoNum2_ge_min, label_pair_partition, and jaccard_tp_le_union (ALL_ZERO_BAD)
