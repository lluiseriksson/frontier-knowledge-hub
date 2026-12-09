# Assemble from Motifs: Efficient Training-Free MILP Instance Generation via Agentic Refinement (`arXiv:2612.10684`)

- **Cycle:** `#2483` | **Contrib:** `#20988` | **Sweep:** `#23159`
- **Opportunity ID:** `OPP-2026-12-09-22685`
- **Domain:** `MILP Motif-DAG Instance Synthesis & Combinatorial Bounds (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_milp_motif_dag_cover.py`](./verify_milp_motif_dag_cover.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=36231394bd698e288fe61294a72c4615621fe0c67c26346a713ae88b6dca174a`
- **Lean 4.36.0 Module:** [`lean/MilpMotifDagCover.lean`](./lean/MilpMotifDagCover.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies independent-set edge linearization x_u + x_v <= 1, weighted set-cover monotonicity, and topological Motif-DAG ordering.

- Verified 3 exact-Q C5 independent-set polytope alpha(C5)=2, weighted set-cover feasibility, and acyclic Motif-DAG checks
- Formalized 20 Init-only Lean 4.36.0 theorems including indep_edge_complement, set_cover_monotone, and dag_topo_trans (ALL_ZERO_BAD)
