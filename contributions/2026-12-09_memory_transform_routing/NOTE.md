# Different Strokes for Different Folks: Memory Transformation Routing for LLM Agents (`arXiv:2612.10320`)

- **Cycle:** `#2617` | **Contrib:** `#21852` | **Sweep:** `#24183`
- **Opportunity ID:** `OPP-2026-12-09-24088`
- **Domain:** `Computation and Language & Agent Memory Routing (cs.CL, cs.AI, cs.IR, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_memory_transform_routing.py`](./verify_memory_transform_routing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6e27adf0a0870c2ae13f86a7273420abeac41ba1825c01e009b436eb8e160d7c`
- **Lean 4.36.0 Module:** [`lean/MemoryTransformRouting.lean`](./lean/MemoryTransformRouting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies pointwise oracle router dominance max_v over fixed and uniform views (49/60), consolidation/augmentation/structuring cardinalities, and budget subsets.

- Verified 3 exact-Q multi-view oracle dominance, memory graph/consolidation cardinality bounds, and token budget retrieval checks
- Formalized 20 Init-only Lean 4.36.0 theorems including oracle_sum_ge_avg2, struct_graph_edges_formula, and budget_monotonicity (ALL_ZERO_BAD)
