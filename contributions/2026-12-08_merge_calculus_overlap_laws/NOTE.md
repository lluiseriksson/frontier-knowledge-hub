# A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs (`arXiv:2612.11518`)

- **Cycle:** `#2105` | **Contrib:** `#18771` | **Sweep:** `#20557`
- **Opportunity ID:** `OPP-2026-12-08-20587`
- **Domain:** `Neural Computation Graph Scaling & Merge Calculus (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_merge_calculus_overlap_laws.py`](./verify_merge_calculus_overlap_laws.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=268d20f686b8c16720b5adae7583a7a5e16e2f8b43ddd9c3c1b51fcd696d77dc`
- **Lean 4.36.0 Module:** [`lean/MergeCalculusOverlapLaws.lean`](./lean/MergeCalculusOverlapLaws.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies convex parent merge weight bounds, master graph overlap recursion J_v = gamma_v sum lambda J_u + eps_v, and path product multiplicativity.

- Verified 10 exact-Q convex parent weight merges, uniform local law invariance, and concatenated DAG path product weights
- Formalized 20 Init-only Lean 4.36.0 theorems including convexNum_lower, stepRec_uniform, and pathWt_mul_concat (ALL_ZERO_BAD)
