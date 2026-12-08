# Sweep #20536 — BrainGraphFormer: Anatomy-Aware Image-to-Graph Prediction of Brain Connectivity from T1-weighted MRI (`arXiv:2612.11648`, Cycle #2084)

- **Date:** 2026-12-08
- **Paper:** *BrainGraphFormer: Anatomy-Aware Image-to-Graph Prediction of Brain Connectivity from T1-weighted MRI*, `arXiv:2612.11648` (`Neuroimaging Connectome Graph Prediction (cs.CV, cs.LG)`)
- **Contribution:** [#18750 — `contributions/2026-12-08_braingraphformer_symmetric_adjacency/NOTE.md`](../contributions/2026-12-08_braingraphformer_symmetric_adjacency/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20566` | **Verifier SHA-256:** `16228bf781761a0e7294d23565481b2a512f278547f6d6a5bbbdded128e1dac1`
- **Verification:** **CLEAN PASS** — `python -W error verify_braingraphformer_symmetric_adjacency.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BraingraphformerSymmetricAdjacency.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q standardized connectome graph invariants including sum(A_ij^2) = 2 sum_{i<j} A_ij^2 over E = N(N-1)/2 edges
- Formalized 20 Init-only Lean 4.36.0 theorems including edgeCount_step, symEntry_diag, and symEntry_symm_val (ALL_ZERO_BAD)
