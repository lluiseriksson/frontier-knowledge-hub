# Student-Aware Distillation for Retrieval-Augmented Generation via Joint Fine-Tuning (`arXiv:2612.10638`)

- **Cycle:** `#2503` | **Contrib:** `#21008` | **Sweep:** `#23179`
- **Opportunity ID:** `OPP-2026-12-09-22705`
- **Domain:** `Retrieval-Augmented Generation & Teacher-Student Joint Distillation (cs.CL, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_rag_joint_distill_fine_tuning.py`](./verify_rag_joint_distill_fine_tuning.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=da98cf2deb5449f0a98f5266b79348bcea96a733c4cf8d7bd651cbaebd6018eb`
- **Lean 4.36.0 Module:** [`lean/RagJointDistillFineTuning.lean`](./lean/RagJointDistillFineTuning.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized RAG marginal probability envelope, joint distillation convex mixture a*lg + (1-a)*ld, and monotone top-k mass coverage.

- Verified 3 exact-Q RAG marginal probability envelope, convex distillation risk bounds, and cumulative top-k retrieval mass checks
- Formalized 20 Init-only Lean 4.36.0 theorems including convex_mix_diff, convex_mix_ge_right, and convex_mix_le_left (ALL_ZERO_BAD)
