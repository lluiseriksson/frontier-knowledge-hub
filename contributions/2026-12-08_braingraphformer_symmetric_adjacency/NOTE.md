# BrainGraphFormer: Anatomy-Aware Image-to-Graph Prediction of Brain Connectivity from T1-weighted MRI (`arXiv:2612.11648`)

- **Cycle:** `#2084` | **Contrib:** `#18750` | **Sweep:** `#20536`
- **Opportunity ID:** `OPP-2026-12-08-20566`
- **Domain:** `Neuroimaging Connectome Graph Prediction (cs.CV, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_braingraphformer_symmetric_adjacency.py`](./verify_braingraphformer_symmetric_adjacency.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=16228bf781761a0e7294d23565481b2a512f278547f6d6a5bbbdded128e1dac1`
- **Lean 4.36.0 Module:** [`lean/BraingraphformerSymmetricAdjacency.lean`](./lean/BraingraphformerSymmetricAdjacency.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies zero-diagonal symmetric connectome matrix A_{ij}=A_{ji}, zero-sum edge standardization, edge count E=N(N-1)/2, and Frobenius symmetry.

- Verified 3 exact-Q standardized connectome graph invariants including sum(A_ij^2) = 2 sum_{i<j} A_ij^2 over E = N(N-1)/2 edges
- Formalized 20 Init-only Lean 4.36.0 theorems including edgeCount_step, symEntry_diag, and symEntry_symm_val (ALL_ZERO_BAD)
